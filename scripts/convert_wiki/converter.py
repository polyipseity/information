"""Core Wikipedia HTML-to-Markdown converter.

Contains ``WikiHtmlConverter``, the main class that walks a BeautifulSoup
HTML tree and emits Markdown text via tag-specific handler methods.

Architecture
------------

The converter follows a **handler protocol**: each HTML tag name maps to a
``_handle_<tag>`` method that returns a ``_HandlerConfig`` (prefix, suffix,
joiner, process_strings).  The ``convert`` method walks the tree, calls
``_dispatch`` to find the right handler, and assembles the result from the
handler's config.

Dispatch is split into three tiers:

1. **Class-gated** (checked first): selflink, bold-italic, audio, image —
   these depend on CSS classes, not tag names.
2. **Explicit tag or parameter checks**: header (``seen_heading_texts``),
   anchor (``<a>`` tag), ol/ul/li (``list_stack``).
3. **Simple tag registry** (``_SIMPLE_TAG_HANDLERS``): 22 tags mapped to
   their handler methods via a class-level dict lookup.

Document-level tree mutations belong in ``pipeline._preprocess_html``, which
runs ``_PREPROCESS_STEPS`` once before the walk.  The walk itself is not
read-only: a few handlers rewrite their own node in place while rendering it.
``_handle_math`` replaces a ``<math>`` element's children with its LaTeX
source, ``_handle_dl`` drops a definition list's whitespace-only text
children before joining its rows, ``_wrap_bare_integer_number`` rewrites an
equation-reference span, and the table handlers (``table_normalize``,
``TableConverter``) normalize the table they are about to render.  ``convert``
therefore mutates the tree it receives; ``pipeline.wiki_html_to_plaintext``
copies the caller's input before preprocessing/conversion so the caller's
original tree is not mutated (enforced by ``test_pipeline``).

Related modules
---------------

- ``inline_context``: pure functions for inline/display-math context
  queries (``_in_inline_context``, ``_is_display_math_only``, etc.).
- ``spacing``: rendered-adjacency predicates — what actually abuts a node
  in the output, past flattened spans and markup that renders nothing.
- ``table``: ``TableConverter`` classmethods for table conversion, plus
  table formatting functions (column padding, blockquote alignment).
- ``pipeline``: orchestration (preprocess → convert → postprocess).
"""

import html
import re
from collections.abc import Callable, Mapping, MutableSet
from dataclasses import replace
from os import PathLike
from urllib.parse import quote, unquote

import pathvalidate
from anyio import Path
from bs4 import BeautifulSoup, NavigableString, PageElement, Tag
from bs4.element import PreformattedString
from country_converter import convert
from yarl import URL

from . import config as _cfg
from . import spacing, table_dom, table_equation, table_normalize
from .inline_context import (
    _blockquote_box_kind,
    _BlockquoteBoxKind,
    _dl_follows_p,
    _in_inline_context,
    _is_display_formula_dl,
    _is_display_math_only,
    _is_indented_dd_row,
)
from .spacing import (
    _BOLD_FONT_STYLE_REGEX,
    _BOLD_OR_ITALIC,
    _HEADER_REGEX,
    _ITALIC_CLASSES,
    _ITALIC_FONT_STYLE_REGEX,
    _NEWLINE_TO_SPACE_MAP,
)
from .table import TableConverter
from .template_config import (
    _BLOCK_TAGS,
    _BLOCKQUOTE_CLASSES,
    _BOXED_CLASSES,
    _DISPLAY_MATH_CONTAINERS,
    _DISPLAY_MATH_ENVIRONMENTS,
    _INLINE_LIST_CLASSES,
)
from .types import _HandlerConfig, _RedirectInfo
from .utils import (
    _balance_brackets,
    _data_mw_payload,
    _encode_fragment,
    _fix_name_maybe,
    _fix_stem,
    _fold_text,
    _get_image_filename,
    _markdown_fragment,
    _markdown_link_target,
    _plain_fragment,
    _strip_url_query,
    _tag_affixes,
)

"""Exported names from this module."""
__all__ = ()

"""Tags that render as lists."""
_LIST_TAGS = frozenset({"ol", "ul"})
"""Collapse runs of empty blockquote lines."""
_COLLAPSE_EMPTY_BLOCKQUOTE_RE = re.compile(r">\n(?:>\n)+")
"""Collapse consecutive spaces."""
_COLLAPSE_SPACES_REGEX = re.compile(r" {2,}")
"""Whitespace runs except hair space (U+200A)."""
_WHITESPACE_EXCEPT_HAIR_RE = re.compile(r"[^\S\u200a]+")
"""Trailing whitespace run except hair space (U+200A)."""
_TRAILING_WHITESPACE_EXCEPT_HAIR_RE = re.compile(r"[^\S\u200a]+\Z")
"""Matches bare URLs for autolink wrapping."""
_BARE_URL_REGEX = re.compile(r"(?:https?://|www\.)[^\s<>]+")
"""Whitespace and separator chars for sidebar tight wrapping."""
_SIDEBAR_TIGHT_WRAPPING_RE = re.compile(r"[ \t]+", re.MULTILINE)
"""Heading tag names (``h1`` through ``h6``)."""
_HEADING_TAGS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})
"""Non-breaking-space indent applied to indented block rows."""
_DL_INDENT = "&nbsp;&nbsp;&nbsp;&nbsp;"
"""Separator joining the rows of a display-math ``<dl>`` onto one line."""
_MATH_DL_ROW_SEPARATOR = f" <br/> {_DL_INDENT} "


def _indent_block_lines(strings: str) -> str:
    """Indent every non-empty line by one definition-list level."""
    indent = f"{_DL_INDENT} "
    return "\n".join(
        f"{indent}{line}" if line.strip() else line for line in strings.split("\n")
    )


def _escape_markdown(text: str) -> str:
    """Escape Markdown special characters in text."""
    return _cfg._MARKDOWN_ESCAPE_REGEX.sub(lambda match: Rf"\{match[0]}", text)


def _wrap_bare_url(text: str) -> str:
    """Wrap a bare URL in autolink brackets (e.g. ``www.example.com`` → ``<www.example.com>``)."""
    if _BARE_URL_REGEX.fullmatch(text):
        return f"<{text}>"
    return text


def _split_boundary_whitespace(strings: str) -> tuple[str, str, str]:
    """Split rendered text into leading whitespace, core, and trailing whitespace.

    Emphasis markers cannot hold a space at their inner edge (``_ text_`` does
    not render as emphasis), so the whitespace runs move outside the markers.
    A hair space (U+200A) stays in the core because it is a deliberate visual
    separator, not layout whitespace.
    """
    leading_match = _WHITESPACE_EXCEPT_HAIR_RE.match(strings)
    leading = leading_match[0] if leading_match else ""
    remainder = strings[len(leading) :]
    trailing_match = _TRAILING_WHITESPACE_EXCEPT_HAIR_RE.search(remainder)
    if trailing_match is None:
        return leading, remainder, ""
    return leading, remainder[: trailing_match.start()], trailing_match[0]


def _paragraph_has_prose(ele: Tag) -> bool:
    """Return True if *ele* carries text outside its math elements."""
    for string in ele.find_all(string=True):
        if not str(string).strip():
            continue
        parent = string.parent
        if (
            isinstance(parent, Tag)
            and parent.find_parent(class_="mwe-math-element") is not None
        ):
            continue
        return True
    return False


def _collapse_whitespace(text: str) -> str:
    """Collapse whitespace runs, preserving hair spaces (U+200A)."""
    text = text.strip(" \t\n\r\x0b\x0c")
    return " ".join(_WHITESPACE_EXCEPT_HAIR_RE.split(text))


def _collect_anchor_fragments(ele: PageElement) -> frozenset[str]:
    """Collect every anchor spelling the source document offers.

    Notes anchor sections by heading text and MediaWiki writes a literal ``.``
    unescaped, so an in-document self-link is the one case where a
    dot-plus-hex run can be settled from evidence instead of plausibility:
    the literal reading is kept when only it names an anchor of this document.
    """
    if not isinstance(ele, Tag):
        return frozenset()
    fragments: set[str] = set()
    for tag in ele.find_all(id=True):
        identifier = str(tag.get("id", "")).strip()
        if not identifier:
            continue
        fragments.add(identifier)
        fragments.add(identifier.replace("_", " "))
    return frozenset(fragments)


def _collect_heading_underscore_spellings(ele: PageElement) -> frozenset[str]:
    """Collect exact heading-text spellings that contain an underscore.

    A fragment that exactly names a heading of this document keeps that
    heading's spelling because the heading text is the authority. Only the
    heading's own text (and the document title text) is collected; heading
    ids are not, so an id whose underscores merely stand in for spaces keeps
    normalising as before.
    """
    if not isinstance(ele, Tag):
        return frozenset()
    spellings: set[str] = set()
    for heading in ele.find_all(re.compile(r"^h[1-6]$", re.I)):
        text = heading.get_text(" ", strip=True)
        if "_" in text:
            spellings.add(text)
    head = ele.find("head")
    if isinstance(head, Tag):
        title = head.find("title")
        if isinstance(title, Tag):
            text = title.get_text(" ", strip=True)
            if "_" in text:
                spellings.add(text)
    return frozenset(spellings)


def _syntaxhighlight_source(ele: Tag) -> tuple[str, str] | None:
    """Return ``(lang, source)`` for a ``syntaxhighlight`` extension wrapper.

    Parsoid serialises the extension invocation as JSON in ``data-mw`` and
    renders the highlighted source into a ``<pre>`` whose ``<span>`` fragments
    keep the styling but not the line breaks, so the original code has to be
    read from the payload rather than from the children.  A missing, malformed,
    or unrelated payload yields ``None`` so the element falls back to its
    generic handling.

    The language is ``"text"`` when the payload carries none: a fence without
    an info string is a bare ``` run, which fails markdownlint MD040.  Wikipedia
    writes ``<syntaxhighlight>`` without ``lang`` for plain blocks, and
    ``text`` is what the notes already use for such blocks.
    """
    raw = ele.get("data-mw")
    if not raw:
        return None
    raw_source = str(raw)
    # Most ``<div>`` elements on a page carry another template's payload, so
    # discard those before paying for a JSON parse.
    if "syntaxhighlight" not in raw_source:
        return None
    payload = _data_mw_payload(ele, "syntaxhighlight")
    if payload is None:
        return None
    source = payload.body.get("extsrc")
    if not isinstance(source, str):
        return None
    lang = payload.attrs.get("lang")
    return (lang if isinstance(lang, str) and lang else "text"), source


def _table_cell_code(source: str) -> str:
    """Render extension source as inline code for a table cell.

    ``TableConverter.process_table_cell`` collapses every newline in a cell
    into a ``<br/>``, which would mangle a fenced block into one cell line and
    break the table around it.  A single ``<code>`` element carries the code
    inline instead: the lines keep their order because the breaks are
    explicit ``<br/>`` tags, the indentation survives as entities because the
    cell pass only expands *leading* whitespace, ``|`` is encoded so the
    source can never read as a pipe-table delimiter, and ``$`` is encoded so a
    dollar in the source stays text instead of opening inline math.
    """
    lines: list[str] = []
    for line in html.escape(source.strip("\n"), quote=False).split("\n"):
        indent = line[: len(line) - len(line.lstrip(" \t"))]
        body = line[len(indent) :].replace("|", "&#124;").replace("$", "&#36;")
        lines.append(indent.replace(" ", "&nbsp;").replace("\t", "&emsp;") + body)
    return f"<code>{'<br/>'.join(lines)}</code>"


class WikiHtmlConverter:
    """Converts Wikipedia HTML elements to Markdown text.

    Parameters
    ----------
    converted_wiki_dir:
        Directory where converted Wikipedia Markdown notes are stored
        (used for symlink creation on redirects).
    converted_wiki_lang_dir:
        Language-specific subdirectory for converted notes.
    """

    def __init__(
        self,
        *,
        converted_wiki_dir: PathLike[str] = _cfg._CONVERTED_WIKI_DIRECTORY,
        converted_wiki_lang_dir: PathLike[
            str
        ] = _cfg._CONVERTED_WIKI_LANGUAGE_DIRECTORY,
        image_metadata: Mapping[str, str] | None = None,
        names_map: Mapping[str, str] | None = None,
        soup: BeautifulSoup | None = None,
        page_name: str | None = None,
    ) -> None:
        """Initialize converter with directory paths and name map."""
        self._converted_wiki_dir = Path(converted_wiki_dir)
        self._converted_wiki_lang_dir = Path(converted_wiki_lang_dir)
        self._image_metadata = image_metadata or {}
        # An empty map is a caller's deliberate override, so only a missing one
        # falls back to the production map; ``utils._fix_name_maybe`` asks the
        # same question the same way.
        self._names_map = names_map if names_map is not None else _cfg._NAMES_MAP
        self._soup: BeautifulSoup = (
            soup if soup is not None else BeautifulSoup("", "html.parser")
        )
        self._page_name = page_name
        self._known_fragments: frozenset[str] = frozenset()
        self._heading_fragment_spellings: frozenset[str] = frozenset()
        self._pending_redirects: list[tuple[str, str]] = []
        # Per-document context: ``convert`` replaces both on entry, so a
        # handler reached outside a conversion reads the empty defaults
        # instead of raising ``AttributeError``.
        self._out_to_archive: MutableSet[str] = set()
        self._redirect_map: Mapping[str, _RedirectInfo] = {}

    def _drain_pending_redirects(self) -> list[tuple[str, str]]:
        """Return the redirect actions collected so far and clear them.

        Conversion appends one action per redirect link it renders, and the
        caller creates the symlinks once the document is converted.  Taking
        the list off the converter keeps a second document on the same
        converter from replaying the first one's actions.
        """
        pending = self._pending_redirects
        self._pending_redirects = []
        return pending

    def _decode_fragment(self, fragment: str) -> str:
        """Decode an ``href`` fragment into plain text."""
        return _plain_fragment(fragment, known_fragments=self._known_fragments)

    def _normalise_fragment(self, fragment: str, *, same_page: bool) -> str:
        """Normalise a link fragment, preserving an exact heading spelling.

        A same-page fragment that exactly names a heading of this document keeps
        that heading's spelling (the heading is the authority). Every other
        fragment keeps the usual normalisation (underscores to spaces, then
        lowercase-first-character fallback), so cross-document links and
        equation anchors like ``math_1`` stay unchanged.
        """
        if same_page and fragment in self._heading_fragment_spellings:
            return fragment
        return _fix_name_maybe(
            fragment,
            replace_underscores=True,
            names_map=self._names_map,
        )

    def _convert_text_node(
        self,
        ele: NavigableString,
        *,
        escape: bool,
        refs: bool,
    ) -> str:
        """Convert a NavigableString text node to Markdown.

        Applies the formatting-agnostic principle: interior formatting
        whitespace is normalized to a single space.  Structural whitespace
        (from ``<br>``, ``<p>``, etc.) is injected by tag handler configs.

        Returns the rendered text, or an empty string for whitespace-only
        nodes that carry no separation value.
        """
        if isinstance(ele, PreformattedString) or isinstance(ele.parent, BeautifulSoup):
            return ""
        text = str(ele)
        # See the formatting-agnostic principle documented above.
        text = text.translate(_NEWLINE_TO_SPACE_MAP)
        text = _COLLAPSE_SPACES_REGEX.sub(" ", text)
        core = text.strip(" ")
        if not core:
            # Preserve a single space between two adjacent inline
            # tokens that would otherwise merge: two emphasis elements
            # (``<b>M</b> <b>L</b>`` → ``__M__ __L__``), two links
            # (``[a](x) [b](y)`` → ``[a](x)[b](y)`` if dropped), or two
            # plain-text runs (``Physics<span> </span>portal`` → the
            # space is the only separation).  The space separates two
            # distinct tokens and must survive whitespace collapsing.
            # Whether two neighbours run together is decided from the
            # character at each rendered edge, not from which tags happen
            # to sit either side.  Math fragments wrapped in a ``texhtml``
            # span (e.g. ``<i>m</i> <i>x</i>``) are an exception:
            # adjacent variables are conventionally tight.
            #
            # The decision uses *rendered* adjacency, not raw siblings:
            # ``_handle_span`` flattens transparent spans, so a
            # whitespace run at a span edge has no direct sibling yet
            # still separates two rendered tokens.  Markup that renders
            # nothing — an empty ``<span>``, or the ``<link>`` elements
            # Parsoid leaves between citations — is stepped over rather
            # than mistaken for the neighbour.
            if spacing._whitespace_run_renders(
                ele, following=False, refs=refs
            ) and spacing._whitespace_run_renders(ele, following=True, refs=refs):
                return " "
            if (
                spacing._in_texhtml(ele)
                and isinstance(raw_prev := ele.previous_sibling, Tag)
                and isinstance(raw_nxt := ele.next_sibling, Tag)
                and self._is_inline_emphasis(raw_prev)
                and self._is_inline_emphasis(raw_nxt)
            ):
                return _cfg._MARKDOWN_SEPARATOR
            return ""
        # A run glued to the text is dropped only at a block boundary,
        # because the block supplies its own newline.  Between two inline
        # tokens the run is the separation they need, and it survives even
        # when the neighbour also ends in whitespace: the two runs are
        # resolved together, so dropping both would merge the tokens
        # (``<span>kg </span> m`` must not become ``kgm``).
        prefix = (
            " "
            if text.startswith(" ")
            and not spacing._meets_block_boundary(ele, following=False, refs=refs)
            else ""
        )
        suffix = (
            " "
            if text.endswith(" ")
            and not spacing._meets_block_boundary(ele, following=True, refs=refs)
            else ""
        )
        rendered = f"{prefix}{core}{suffix}"
        return _escape_markdown(rendered) if escape else rendered

    def convert(
        self,
        ele: PageElement,
        *,
        out_to_archive: MutableSet[str],
        list_stack: tuple[int, ...] = (),
        escape: bool = True,
        refs: bool,
        redirect_map: Mapping[str, _RedirectInfo],
        seen_heading_texts: set[str] | None = None,
    ) -> str:
        """Convert a Wikipedia HTML element tree to a Markdown string."""
        # Anchor spellings and heading-dedup state are per-document: created
        # once at the external entry and threaded through the recursion so
        # repeated convert() calls on the same instance start clean (MD024
        # formatting-agnostic test).
        if seen_heading_texts is None:
            seen_heading_texts = set()
            self._known_fragments = _collect_anchor_fragments(ele)
            self._heading_fragment_spellings = _collect_heading_underscore_spellings(
                ele
            )

        # ---- Formatting-agnostic principle ----
        # HTML-to-Markdown conversion must be invariant under formatting
        # whitespace in the HTML source. All NavigableString text nodes
        # must have their interior formatting whitespace (newlines, tabs,
        # carriage returns) normalized to a single space before any
        # further processing. Structural whitespace from <br>, <p>, <li>,
        # block-level suffixes, and similar semantic elements is injected
        # by the tag handler configs, not the text nodes. Keeping
        # normalization in the NavigableString handler and ensuring all
        # process_strings callbacks downstream only react to structural
        # newlines guarantees this property.

        if not isinstance(ele, Tag):
            if isinstance(ele, NavigableString):
                return self._convert_text_node(ele, escape=escape, refs=refs)
            return ""

        classes = frozenset(ele.get_attribute_list("class"))
        if spacing._discards_subtree(classes, refs=refs):
            return ""

        if "reference" in classes:
            ref_link = ele.find("a", href=lambda v: v and "#cite_note-" in v)
            if ref_link:
                ref_content = ref_link.get_text(strip=True).strip("[]")
                if " " in ref_content:
                    group, number = ref_content.split(" ", 1)
                    fragment = f"^{group}-{number}"
                else:
                    fragment = f"^ref-{ref_content}"
                return (
                    f"<sup>[{_escape_markdown(f'[{ref_content}]')}]"
                    f"({_markdown_fragment(fragment)})</sup>"
                )

        self._out_to_archive = out_to_archive
        self._redirect_map = redirect_map

        config = self._dispatch(
            ele,
            classes,
            list_stack=list_stack,
            seen_heading_texts=seen_heading_texts,
            refs=refs,
        )
        if config is None:
            config = _HandlerConfig()

        indent_dd = ele.name == "dd" and _is_indented_dd_row(ele)

        # An unwrapped col-begin layout table leaves its cell <dl>s as direct
        # children of a <div class="col-begin"> (see
        # table_normalize._transform_col_begin_table).  The blank-line dl
        # joiner renders each <dt> term as a standalone bold paragraph, which
        # markdownlint MD036 (no-emphasis-as-heading) false-positives on.
        # Emit the same per-line suppression the bold-only <p> and duplicate
        # heading (MD024) paths emit; the comment must sit directly above the
        # term with no blank line in between.  Scoped to col-begin terms only,
        # so ordinary definition lists are untouched.
        if ele.name == "dt" and self._in_col_begin_container(ele):
            config = replace(
                config,
                prefix="<!-- markdownlint-disable-next-line MD036 -->\n"
                + config.prefix,
            )

        # Ensure a single blank line separates a single-newline block from a
        # following heading (markdownlint MD022/MD032). Blocks already ending
        # in "\n\n" are left untouched to avoid double blank lines.
        if config.suffix == "\n":
            nxt = spacing._effective_sibling_skipping(
                ele, following=True, skip_whitespace=True, refs=refs
            )
            if isinstance(nxt, Tag) and (
                _HEADER_REGEX.match(nxt.name)
                or "mw-heading" in frozenset(nxt.get_attribute_list("class"))
            ):
                config = replace(config, suffix="\n\n")

        joiner = config.joiner
        process_strings = config.process_strings
        if config.list_stack is not None:
            list_stack = config.list_stack

        if "hatnote" in classes:
            # Hatnotes render as list items. Strip the hatnote's own emphasis
            # markers, but keep them when the hatnote element itself is an
            # emphasis tag (<b>/<i>/<em>/<strong>) rendered as emphasis.
            strip_own_emphasis = ele.name not in _BOLD_OR_ITALIC
            prefix = (
                config.prefix.removesuffix("_") if strip_own_emphasis else config.prefix
            )
            suffix = (
                config.suffix.removeprefix("_") if strip_own_emphasis else config.suffix
            )
            config = replace(config, prefix=f"- {prefix}")
            # Find the next non-empty sibling, skipping whitespace, empty
            # spans, and <link>/<style> elements.
            nxt = ele.find_next_sibling()
            while isinstance(nxt, Tag) and (
                "mw-empty-elt" in frozenset(nxt.get_attribute_list("class"))
                or nxt.name in {"link", "style"}
            ):
                nxt = nxt.find_next_sibling()
            if isinstance(nxt, Tag) and (
                nxt.name == "figure"
                or nxt.name == "blockquote"
                or _BOXED_CLASSES & frozenset(nxt.get_attribute_list("class"))
            ):
                config = replace(config, suffix=f"{suffix}\n\n")
            elif spacing._effective_sibling_is_heading(ele):
                config = replace(config, suffix=f"{suffix}\n\n")
            else:
                config = replace(config, suffix=f"{suffix}\n")
            original_process = process_strings

            def _hatnote_process(strings: str) -> str:
                """Process hatnote text by stripping leading whitespace."""
                return original_process(strings).lstrip("\n ")

            process_strings = _hatnote_process

        if (
            "sidebar-caption" in classes or "infobox-caption" in classes
        ) and self._in_table_cell(ele):
            # Inside an infobox/sidebar cell, the caption follows the image
            # or math on the same cell line; separate it with a ``<br/>``
            # line break.  Applied after dispatch so it composes with the
            # emphasis handler when the caption has an inline italic/bold
            # style (which otherwise suppresses the div handler).
            config = replace(
                config,
                prefix=f" <br/> {config.prefix}" if config.prefix else " <br/> ",
            )

        blockquote_join_blocks = False
        if {"sidebar-navbar", "navbar"} & classes:
            parent = ele.parent
            while parent is not None:
                parent_classes = parent.get_attribute_list("class")
                if "sidebar-navbar" in parent_classes or "navbar" in parent_classes:
                    break
                parent = parent.parent
            if parent is None:
                original_process = process_strings

                def process_strings_comment(strings: str) -> str:
                    """Wrap processed text in HTML comment markers."""
                    result = original_process(strings).strip()
                    return f"<!-- {result} --> " if result else result

                process_strings = process_strings_comment
                config = replace(config, prefix="", suffix="")

        box_kind = _blockquote_box_kind(ele)
        if box_kind is not None:
            original_process = process_strings
            if box_kind is _BlockquoteBoxKind.SISTER:

                def process_strings_sistersitebox(strings: str) -> str:
                    """Collapse sistersitebox image + text onto one blockquote line."""
                    strings = original_process(strings)
                    collapsed = " ".join(strings.split())
                    return f"> {collapsed}"

                config = replace(config, suffix="\n\n")
                process_strings = process_strings_sistersitebox
            elif box_kind is _BlockquoteBoxKind.QUOTE:
                has_box_title = _BLOCKQUOTE_CLASSES & classes and bool(
                    table_equation._find_box_title(ele, has_numblk=False)
                )
                blockquote_join_blocks = True

                def process_strings_blockquote(strings: str) -> str:
                    """Collapse whitespace runs within blockquote content."""
                    strings = original_process(strings)
                    # Collapse per line, preserving newlines between the box
                    # title and its paragraphs (e.g. ``__Proof__`` gets its own
                    # ``> `` line inside the blockquote).
                    strings = "\n\n".join(
                        "\n".join(
                            _collapse_whitespace(line) for line in para.split("\n")
                        )
                        for para in strings.split("\n\n")
                    )
                    result = "\n".join(
                        f">{content and ' '}{content}"
                        for content in (
                            _collapse_whitespace(line).strip()
                            for line in strings.strip().splitlines()
                        )
                    )
                    result = _COLLAPSE_EMPTY_BLOCKQUOTE_RE.sub(">\n", result)
                    # Separate the box title from its body with a blank ``> `` line.
                    if has_box_title:
                        result = re.sub(
                            r"^(> [^\n]+)\n(> \S)", r"\1\n>\n\2", result, count=1
                        )
                    return result

                config = replace(config, suffix="\n\n")
                process_strings = process_strings_blockquote
            else:
                # _BlockquoteBoxKind.INDENT: indent borderless box content as
                # an inner detail of the blockquote-box emitter.

                def process_strings_indented_box(strings: str) -> str:
                    """Indent borderless box blockquote content."""
                    return _indent_block_lines(original_process(strings))

                config = replace(config, suffix="\n\n")
                process_strings = process_strings_indented_box

        children = tuple(ele.children)
        child_strings, list_stack = self._convert_children(
            ele,
            list_stack=list_stack,
            out_to_archive=out_to_archive,
            escape=escape,
            refs=refs,
            redirect_map=redirect_map,
            seen_heading_texts=seen_heading_texts,
        )
        if (
            blockquote_join_blocks
            and not self._in_table_cell(ele)
            and not self._in_list_item(ele)
        ):
            parts: list[str] = []
            for child, rendered in zip(children, child_strings, strict=True):
                if parts and isinstance(child, Tag) and child.name in _BLOCK_TAGS:
                    parts.append("\n\n")
                parts.append(rendered)
            strings = "".join(parts)
        else:
            strings = joiner.join(child_strings)
        # When a list (<ul>/<ol>) is followed by a display-math-only <p>,
        # strip the trailing \n from the list output AND reduce the suffix
        # from "\n\n" to "\n" so the <p> prefix (space) can join the
        # equation to the last list item on the same line.  The <li> items
        # each end with \n (their suffix), so even after stripping one \n
        # from strings, the list suffix must also be reduced to avoid
        # re-creating the blank line.
        #
        # A continuation ``<dl><dd>`` immediately after the list belongs to
        # the last list item.  Strip the list's trailing newline and suffix
        # so the ``<dl>`` continuation prefix can join that item inline.
        if ele.name in _LIST_TAGS and config.suffix == "\n\n":
            nxt = spacing._effective_sibling_skipping(
                ele, following=True, skip_whitespace=True, refs=refs
            )
            if isinstance(nxt, Tag) and nxt.name == "p" and _is_display_math_only(nxt):
                strings = strings.rstrip("\n")
                config = replace(config, suffix="")
            elif isinstance(nxt, Tag) and nxt.name == "dl":
                prev_of_dl = self._content_sibling(nxt, following=False)
                if prev_of_dl is ele:
                    strings = strings.rstrip("\n")
                    config = replace(config, suffix="")
        # When a <p> is followed by a display-math-only <dl>, strip the
        # trailing \n\n from the <p> output so the <dl> content (with its
        # " <p> " prefix) joins inline on the same line.
        if ele.name == "p" and config.suffix == "\n\n":
            nxt = spacing._effective_sibling_skipping(
                ele, following=True, skip_whitespace=True, refs=refs
            )
            if isinstance(nxt, Tag) and _is_display_formula_dl(nxt):
                strings = strings.rstrip("\n")
                config = replace(config, suffix="")
        if config.full_result:
            return process_strings(strings) or ""
        leading = ""
        trailing = ""
        if config.push_boundary_whitespace:
            leading, strings, trailing = _split_boundary_whitespace(strings)
        strings = process_strings(strings)
        if indent_dd and strings:
            strings = _indent_block_lines(strings)
        if not strings:
            # An empty body renders nothing, and the affixes belong to the
            # content they wrap: a kept prefix would leave a stray marker
            # (``[](url)`` for a link whose content rendered empty, ``- `` for
            # an empty list item, a bare separator row for an empty table
            # row) and a kept suffix a dangling newline.  Every fixture in the
            # snapshot corpus that reaches this point renders nothing.
            return ""
        return f"{leading}{config.prefix}{strings}{config.suffix}{trailing}"

    def _dispatch(
        self,
        ele: Tag,
        classes: frozenset[str],
        *,
        list_stack: tuple[int, ...],
        seen_heading_texts: set[str],
        refs: bool,
    ) -> _HandlerConfig | None:
        """Dispatch to a handler for the given element."""
        if header_match := _HEADER_REGEX.match(ele.name):
            return self._handle_header(
                ele,
                classes,
                level=int(header_match[1]),
                seen_heading_texts=seen_heading_texts,
            )

        # A document ``<title>`` is the page's level-1 heading.  Only the
        # document title (direct child of ``<head>``) qualifies: SVG and other
        # inline ``<title>`` elements are descriptive text, not headings.
        if (
            ele.name == "title"
            and isinstance(ele.parent, Tag)
            and ele.parent.name == "head"
        ):
            return self._handle_header(
                ele, classes, level=1, seen_heading_texts=seen_heading_texts
            )

        if any(c.startswith("mw-selflink") for c in classes):
            return self._handle_selflink(ele, classes)

        is_hatnote = "hatnote" in classes
        if (
            not is_hatnote or ele.name in _BOLD_OR_ITALIC
        ) and spacing._renders_emphasis(ele):
            return self._handle_bold_italic(ele, classes, refs=refs)

        if {"mw-tmh-play", "oo-ui-buttonElement-button"} & classes:
            return self._handle_audio(ele, classes)

        if (
            ele.name == "img"
            and not {
                "mwe-math-fallback-image-display",
                "mwe-math-fallback-image-inline",
            }
            & classes
        ):
            return self._handle_image(ele, classes)

        if ele.name == "a" and "mw-file-description" not in classes:
            return self._handle_anchor(ele, classes)

        if ele.name == "ol":
            return self._handle_ol(ele, classes, list_stack)
        if ele.name == "ul" and _INLINE_LIST_CLASSES & classes:
            return self._handle_inline_list(ele, classes)
        if ele.name == "ul":
            return self._handle_ul(ele, classes, list_stack)
        if ele.name == "li":
            return self._handle_li(ele, classes, list_stack)

        # Simple tag dispatch via registry (no extra params, no class gates).
        handler = self._SIMPLE_TAG_HANDLERS.get(ele.name)
        if handler is not None:
            return handler(self, ele, classes)

        return None

    def _convert_children(
        self,
        ele: Tag,
        *,
        list_stack: tuple[int, ...],
        out_to_archive: MutableSet[str],
        escape: bool,
        refs: bool,
        redirect_map: Mapping[str, _RedirectInfo],
        seen_heading_texts: set[str],
    ) -> tuple[list[str], tuple[int, ...]]:
        """Render the element's children in document order."""
        rendered: list[str] = []
        for child in ele.children:
            if (
                list_stack
                and list_stack[-1] >= 0
                and isinstance(child, Tag)
                and child.name == "li"
            ):
                list_stack = (*list_stack[:-1], list_stack[-1] + 1)
            rendered.append(
                self.convert(
                    child,
                    out_to_archive=out_to_archive,
                    list_stack=list_stack,
                    escape=escape and ele.name not in {"code", "math"},
                    refs=refs,
                    redirect_map=redirect_map,
                    seen_heading_texts=seen_heading_texts,
                )
            )
        return rendered, list_stack

    # --- Tag handlers ---

    def _handle_br(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig | None:
        """Render a <br> tag as a newline, except Safari's interchange marker.

        Safari's clipboard HTML opens a copied element with
        ``<br class="Apple-interchange-newline">``.  That marker records a
        selection boundary, not a line break, so a newline there would split
        the enclosing emphasis span into the literal ``__ text__``.
        """
        if "Apple-interchange-newline" in classes:
            return None

        def process(strings: str) -> str:
            """Append newline to strings."""
            return f"{strings}\n"

        return _HandlerConfig(process_strings=process)

    def _handle_header(
        self,
        ele: Tag,
        classes: frozenset[str],
        level: int,
        seen_heading_texts: set[str],
    ) -> _HandlerConfig:
        """Render a heading with Markdown # markers."""
        prefix = f"{'#' * level} "
        suffix = "\n\n"

        def process(strings: str) -> str:
            """Fix name casing in heading text; suppress MD024 on repeats.

            Anchors in front of or behind the heading text move onto their
            own lines so the heading itself stays plain.
            """
            s = strings
            leading: list[str] = []
            trailing: list[str] = []
            while True:
                m = re.match(r'\s*<a id="[^"]*"></a>\s*', s)
                if m:
                    leading.append(m.group(0).strip())
                    s = s[m.end() :]
                else:
                    break
            while True:
                m = re.search(r'\s*<a id="[^"]*"></a>\s*$', s)
                if m:
                    trailing.insert(0, m.group(0).strip())
                    s = s[: m.start()]
                else:
                    break
            text = _fix_name_maybe(
                s.strip(),
                names_map=self._names_map,
                lowercase_fallback=True,
            )
            key = text.casefold()
            heading = f"{prefix}{text}"
            if key in seen_heading_texts:
                heading = f"<!-- markdownlint-disable-next-line MD024 -->\n{heading}"
            else:
                seen_heading_texts.add(key)
            parts: list[str] = []
            if leading:
                parts.append("\n".join(leading))
            parts.append(heading)
            if trailing:
                parts.append("\n".join(trailing))
            return "\n\n".join(parts)

        return _HandlerConfig(prefix="", suffix=suffix, process_strings=process)

    def _handle_selflink(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render a self-link as a relative Markdown link."""
        href = str(ele.get("href", ""))
        wiki_prefix = f"{_cfg._WIKI_HOST_URL}/wiki/"
        if href.startswith(wiki_prefix):
            title = unquote(href[len(wiki_prefix) :].split("#")[0]).replace("_", " ")
        elif href.startswith("/wiki/"):
            title = unquote(href[6:].split("#")[0]).replace("_", " ")
        elif href.startswith("./"):
            # Relative self-link: extract page name from href.
            title = unquote(href[2:].split("#")[0]).replace("_", " ")
        else:
            title = ele.get_text(strip=True)
        info = self._redirect_map.get(title, _RedirectInfo(to=title))
        to = info.to
        # Extract fragment from href for relative links (e.g. ./Page#math_3).
        # info.tofragment is empty for self-links, so we must parse it from
        # the href to normalize the fragment (underscores -> spaces) and keep
        # it in sync with the anchor produced by _equation_reference_anchor.
        if "#" in href:
            to_fragment = self._decode_fragment(href.split("#", 1)[1])
        else:
            to_fragment = info.tofragment
        to_filename = _fix_name_maybe(
            to, replace_underscores=True, names_map=self._names_map
        )

        # Same-page detection: use fragment-only.
        normalized_page = (
            _fix_name_maybe(
                self._page_name,
                replace_underscores=True,
                names_map=self._names_map,
            )
            if self._page_name
            else None
        )
        # ``mw-selflink-fragment`` already identifies the anchor as the
        # current page, so it renders as a fragment even when the caller
        # did not supply ``page_name`` (e.g. clipboard conversion).
        same_page = "mw-selflink-fragment" in classes or bool(
            normalized_page and _fix_stem(to_filename) == _fix_stem(normalized_page)
        )
        norm_frag = (
            self._normalise_fragment(to_fragment, same_page=same_page)
            if to_fragment
            else ""
        )
        if same_page:
            target = (
                f"#{_encode_fragment(norm_frag)}"
                if norm_frag
                else _markdown_link_target(to_filename)
            )
        else:
            target = _markdown_link_target(to_filename, norm_frag)

        def process(strings: str) -> str:
            """Strip and flatten self-link display text."""
            return strings.strip().replace("\n", " <br/> ")

        return _HandlerConfig(
            prefix="[",
            suffix=f"]({target})",
            process_strings=process,
        )

    @classmethod
    def _has_emphasis_ancestor(cls, ele: Tag, *, bold: bool) -> bool:
        """Return whether an ancestor already renders the same emphasis.

        Wrappers that never emit Markdown emphasis are skipped: ``mw-heading``
        (rendered with ``#`` markers), ``hatnote`` (rendered as a list item,
        whose own CSS emphasis is deliberately not emitted), and bold wrappers
        around a bare list (whose bold is pushed onto the list items).
        """
        for ancestor in ele.parents:
            if not isinstance(ancestor, Tag):
                continue
            if {"mw-heading", "hatnote"} & frozenset(
                ancestor.get_attribute_list("class")
            ):
                continue
            if bold and (cls._is_list_only(ancestor) or cls._has_list_child(ancestor)):
                continue
            style = str(ancestor.get("style", ""))
            if bold:
                if ancestor.name in {"b", "strong"} or _BOLD_FONT_STYLE_REGEX.search(
                    style
                ):
                    return True
            elif ancestor.name in {"em", "i"} or _ITALIC_FONT_STYLE_REGEX.search(style):
                return True
        return False

    @staticmethod
    def _sole_bold_child(ele: Tag) -> Tag | None:
        """Return the single ``<b>``/``<strong>`` child if *ele* contains only bold + whitespace.

        Only checks ``<b>`` and ``<strong>`` (not ``<em>``/``<i>``), because
        bold-only paragraphs in Wikipedia "See also" sections are category
        headers that trigger MD036.
        """
        _BOLD_ONLY = frozenset({"b", "strong"})
        content_children = [
            c
            for c in ele.children
            if not (isinstance(c, NavigableString) and not c.strip())
        ]
        if (
            len(content_children) == 1
            and isinstance(content_children[0], Tag)
            and content_children[0].name in _BOLD_ONLY
        ):
            return content_children[0]
        return None

    @classmethod
    def _is_list_only(cls, ele: Tag) -> bool:
        """Return whether *ele*'s content consists solely of lists.

        Emphasis around a whole list has no Markdown representation: wrapping
        the rendered list (``__- a <br/> - b__``) leaves the item markers inside
        the emphasis span.  Such wrappers push the emphasis onto each item
        instead, and this predicate recognises them.
        """
        children = [
            c
            for c in ele.children
            if not (isinstance(c, NavigableString) and not c.strip())
        ]
        if not children:
            return False
        return all(
            isinstance(child, Tag)
            and (child.name in _LIST_TAGS or cls._is_list_only(child))
            for child in children
        )

    @classmethod
    def _has_list_child(cls, ele: Tag) -> bool:
        """Return whether *ele* contains at least one direct list child.

        Used alongside ``_is_list_only`` for emphasis propagation: when a
        bold container has both list and non-list children (e.g. a portal-bar
        with a header ``<span>`` + ``<ul>``), emphasis must be pushed inward
        to individual list items and non-list children rather than wrapping
        the whole block.
        """
        return any(
            isinstance(child, Tag) and child.name in _LIST_TAGS
            for child in ele.children
        )

    def _bold_list_items(self, ele: Tag) -> None:
        """Wrap every list item's content in ``<b>`` so bold survives."""
        for list_ele in ele.find_all(list(_LIST_TAGS)):
            for item in list_ele.find_all("li", recursive=False):
                table_normalize._wrap_children(item, self._soup, "b")

    def _apply_equation_reference_fixes(
        self,
        ele: Tag,
        prefix: str,
    ) -> str:
        """Apply equation-reference anchor and parentheses to numblk spans.

        Equation-reference numbers (the ``math_N`` / ``math_Eq.N`` spans
        inside numblk tables) need two fixes: (1) an ``<a id>`` anchor so
        prose links to the equation resolve, and (2) parentheses around
        bare-integer numbers, which Wikipedia renders via CSS pseudo-elements.

        Returns the updated prefix string.
        """
        if self._is_equation_reference(ele):
            prefix = f"{self._equation_reference_anchor(ele)}{prefix}"
            self._wrap_bare_integer_number(ele)
        return prefix

    @staticmethod
    def _is_math_only_emphasis(ele: Tag) -> bool:
        """Whether *ele* is emphasis that wraps only math and optional dash.

        Math cannot sit inside Markdown emphasis.  A narrow case (single-letter
        math plus hyphen/en dash) was previously unwrapped; this generalizes to
        any emphasis whose non-math text is only whitespace or a bare dash.
        ``_math_sibling_container`` steps past such wrappers so inline/block
        classification sees the real prose container.
        """
        if ele.name not in {"em", "i"}:
            return False
        if ele.find("math") is None:
            return False
        for string in ele.find_all(string=True):
            text = str(string).strip()
            if not text:
                continue
            parent = string.parent
            if isinstance(parent, Tag):
                if parent.find_parent("math"):
                    continue
                if parent.find_parent(
                    class_=lambda classes: (
                        bool(classes)
                        and any(
                            token in " ".join(classes).lower()
                            for token in (
                                "mwe-math",
                                "texhtml",
                                "mjx",
                                "katex",
                                "mathjax",
                            )
                        )
                    )
                ):
                    continue
                if parent.name in {"annotation", "script", "style"}:
                    continue
            if text not in {"-", "–", "—"}:
                return False
        return True

    def _handle_bold_italic(
        self, ele: Tag, classes: frozenset[str], *, refs: bool
    ) -> _HandlerConfig:
        """Render bold/italic text with Markdown emphasis markers.

        Emphasis already opened by an ancestor is not re-opened: Markdown has
        no nested-bold concept, and Wikipedia markup routinely nests bold
        containers (e.g. a CSS-bold ``sidebar-list-title`` around a
        presenter-synthesised ``<b>``), which would otherwise render as the
        meaningless ``____text____``.

        *refs* is the rendering mode ``convert`` carries: it decides whether a
        citation's markup counts as content when the neighbour search looks
        for what actually abuts the emphasis run.
        """
        if self._is_math_only_emphasis(ele):
            return _HandlerConfig()
        bold = spacing._renders_bold(ele) and "mw-heading" not in classes
        italic = spacing._renders_italic(ele)
        if bold and self._is_list_only(ele):
            # A bolded list is rendered by bolding each item, not by wrapping
            # the whole list (which would leave ``- `` markers inside ``__``).
            self._bold_list_items(ele)
            bold = False
        if bold and self._has_list_child(ele):
            # Emphasis propagation past Markdown constraints: a bold container
            # with both list and non-list children (e.g. portal-bar with a
            # header ``<span>`` + ``<ul>``) cannot wrap the whole block in
            # ``__...__`` because that would leave ``- `` markers inside the
            # emphasis span.  Push bold inward: bold each list item's content
            # and wrap non-list direct children (e.g. the header) in ``<b>``.
            self._bold_list_items(ele)
            for child in list(ele.children):
                if isinstance(child, Tag) and child.name not in _LIST_TAGS:
                    table_normalize._wrap_children(child, self._soup, "b")
            bold = False

            # Apply blockquote wrapping: emphasis is already at content level,
            # blockquote wraps outside.  ``process_strings`` runs on inner
            # content BEFORE prefix/suffix, so ``> `` wraps the inner content
            # and the (empty) prefix stays outside.
            def _portal_blockquote_process(strings: str) -> str:
                """Wrap portal-bar content lines in blockquote prefix."""
                lines = strings.strip().split("\n")
                result: list[str] = []
                for line in lines:
                    stripped = line.strip()
                    result.append(f"> {stripped}" if stripped else ">")
                return "\n".join(result)

            return _HandlerConfig(
                prefix="", suffix="\n\n", process_strings=_portal_blockquote_process
            )
        if bold and self._has_emphasis_ancestor(ele, bold=True):
            bold = False
        if italic and self._has_emphasis_ancestor(ele, bold=False):
            italic = False
        bold_str = "__" if bold else ""
        italic_str = "_" if italic else ""
        prefix = f"{bold_str}{italic_str}"
        suffix = f"{italic_str}{bold_str}"
        if spacing._needs_separator_before(
            spacing._rendered_neighbour(ele, following=False, refs=refs)
        ):
            prefix = f"{_cfg._MARKDOWN_SEPARATOR}{prefix}"
        if spacing._needs_separator_after(
            spacing._rendered_neighbour(ele, following=True, refs=refs)
        ):
            suffix += _cfg._MARKDOWN_SEPARATOR

        # Equation-reference numbers (the ``math_N`` / ``math_Eq.N`` spans
        # inside numblk tables) need two fixes that the generic handler
        # misses: (1) an ``<a id>`` anchor so prose links to the equation
        # resolve, and (2) parentheses around bare-integer numbers, which
        # Wikipedia renders via CSS pseudo-elements. Both paths (numblk in a
        # ``div.equation-box`` and standalone numblk tables) route the number
        # span through here, so this is the single unified fix point.
        prefix = self._apply_equation_reference_fixes(ele, prefix)

        in_cell = ele.name in table_dom._TD_OR_TH

        def process(strings: str) -> str:
            """Wrap a bare URL, applying table cell processing inside a cell."""
            body = _wrap_bare_url(strings)
            return TableConverter.process_table_cell(body) if in_cell else body

        return _HandlerConfig(
            prefix=prefix,
            suffix=suffix,
            process_strings=process,
            push_boundary_whitespace=True,
        )

    def _handle_s(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <s> as strikethrough Markdown."""
        prefix, suffix = _tag_affixes("s")
        return _HandlerConfig(prefix=prefix, suffix=suffix)

    @staticmethod
    def _is_equation_reference(ele: Tag) -> bool:
        """Detect a numblk equation-reference number span.

        These carry an ``id`` of the form ``math_N`` / ``math_Eq.N`` and the
        ``nourlexpansion`` / ``reference`` classes. The ``id`` is the anchor
        target that prose links (``#math_N``) point at.
        """
        if not (ele_id := ele.get("id")):
            return False
        if not re.fullmatch(r"math[_.].+", str(ele_id)):
            return False
        classes = frozenset(ele.get_attribute_list("class"))
        return bool(classes & {"nourlexpansion", "reference"})

    def _equation_reference_anchor(self, ele: Tag) -> str:
        """Build the Markdown ``<a id>`` anchor for an equation reference.

        The anchor id must match the fragment used by prose links. Both bare
        ``math_1`` and dotted ``math_Eq.1`` ids are normalized via
        ``_fix_name_maybe`` (underscores -> spaces) so the anchor matches
        the normalized Wikipedia fragment (``#math%201``, ``#math%20Eq.1``).
        """
        ele_id = str(ele["id"])
        anchor_id = _fix_name_maybe(
            ele_id, replace_underscores=True, names_map=self._names_map
        )
        return f'<a id="{anchor_id}"></a> '

    @staticmethod
    def _wrap_bare_integer_number(ele: Tag) -> None:
        """Wrap a bare-integer equation number in parentheses in place.

        Wikipedia renders the surrounding parentheses via CSS
        pseudo-elements; the converter must materialize them. Labels such as
        ``Eq.1`` and the ``numblk-raw-n`` opt-out class are left untouched.
        """
        if "numblk-raw-n" in frozenset(ele.get_attribute_list("class")):
            return
        text = ele.get_text(strip=True)
        if re.fullmatch(r"\d+", text):
            ele.clear()
            ele.string = f"({text})"

    def _handle_sub(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <sub> as subscript Markdown."""
        prefix, suffix = _tag_affixes("sub")
        return _HandlerConfig(prefix=prefix, suffix=suffix)

    def _handle_sup(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <sup> as superscript Markdown."""
        prefix, suffix = _tag_affixes("sup")
        return _HandlerConfig(prefix=prefix, suffix=suffix)

    def _handle_u(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <u> as underline."""
        prefix, suffix = _tag_affixes("u")
        return _HandlerConfig(prefix=prefix, suffix=suffix)

    def _handle_big(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <big> text."""
        prefix, suffix = _tag_affixes("big")
        return _HandlerConfig(prefix=prefix, suffix=suffix)

    def _handle_span(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig | None:
        """Handle <span> elements: transparent spans render nothing of their own."""
        # Template anchors (e.g. {{anchor|...}}) are empty spans carrying
        # ``class="anchor"`` and an ``id``.  Emit a matching ``<a id>``
        # definition so in-document fragment links resolve.
        if "anchor" in classes and ele.get("id"):
            anchor_id = _fix_name_maybe(
                str(ele.get("id")),
                replace_underscores=True,
                names_map=self._names_map,
            )

            def process(strings: str) -> str:
                """Emit the anchor, keeping any rendered content after it."""
                text = strings.strip()
                if text:
                    return f'<a id="{anchor_id}"></a> {text}'
                return f'<a id="{anchor_id}"></a> '

            return _HandlerConfig(prefix="", suffix="", process_strings=process)
        return None

    @staticmethod
    def _in_list_item(ele: Tag) -> bool:
        """Return True when *ele* is nested inside a list item (<li>)."""
        return any(isinstance(p, Tag) and p.name == "li" for p in ele.parents)

    @staticmethod
    def _in_table_cell(ele: Tag) -> bool:
        """Check if element is nested inside a <td> or <th>."""
        return any(
            isinstance(p, Tag) and p.name in table_dom._TD_OR_TH for p in ele.parents
        )

    @staticmethod
    def _in_col_begin_container(ele: Tag) -> bool:
        """Return True when *ele* is inside an unwrapped col-begin container.

        ``table_normalize._transform_col_begin_table`` renames a layout table
        to ``<div class="col-begin">`` and keeps the class token, so this is
        the contract both the MD036 term suppression and the dl joiner rely on.
        """
        return any(
            isinstance(ancestor, Tag)
            and ancestor.name == "div"
            and "col-begin" in ancestor.get_attribute_list("class")
            for ancestor in ele.parents
        )

    @staticmethod
    def _is_inline_emphasis(ele: Tag) -> bool:
        """Return True for inline emphasis elements.

        Covers the explicit emphasis tags (``b``, ``em``, ``i``, ``strong``)
        and ``<span>`` elements whose inline style forces bold or italic
        (e.g. ``font-weight: bold`` / ``font-style: italic``).
        """
        if ele.name in _BOLD_OR_ITALIC:
            return True
        if ele.name == "span":
            style = str(ele.get("style", ""))
            return bool(
                _BOLD_FONT_STYLE_REGEX.search(style)
                or _ITALIC_FONT_STYLE_REGEX.search(style)
                or _ITALIC_CLASSES.intersection(ele.get_attribute_list("class"))
            )
        return False

    @staticmethod
    def _content_sibling(ele: Tag, *, following: bool) -> Tag | None:
        """Return the first content sibling, skipping ``<link>``/``<style>``.

        When *following* is True, walks forward (``find_next_sibling``);
        otherwise walks backward (``find_previous_sibling``).  Returns the
        first ``Tag`` that is not a ``<link>`` or ``<style>`` element, or
        ``None`` if no such sibling exists.
        """
        if following:
            nxt = ele.find_next_sibling()
            while isinstance(nxt, Tag) and nxt.name in {"link", "style"}:
                nxt = nxt.find_next_sibling()
            return nxt if isinstance(nxt, Tag) else None
        prev = ele.find_previous_sibling()
        while isinstance(prev, Tag) and prev.name in {"link", "style"}:
            prev = prev.find_previous_sibling()
        return prev if isinstance(prev, Tag) else None

    @staticmethod
    def _next_significant_sibling_tag(
        ele: PageElement, *, following: bool
    ) -> Tag | None:
        """Return the next significant sibling tag.

        Skips whitespace-only text nodes and ``<link>``/``<style>`` tags,
        matching the content-sibling logic used for structural decisions.
        """
        sib = ele.next_sibling if following else ele.previous_sibling
        while sib is not None:
            if isinstance(sib, NavigableString):
                if not sib.strip():
                    sib = sib.next_sibling if following else sib.previous_sibling
                    continue
                return None
            if isinstance(sib, Tag):
                if sib.name in {"link", "style"}:
                    sib = sib.next_sibling if following else sib.previous_sibling
                    continue
                return sib
            return None
        return None

    @staticmethod
    def _tag_starts_with_heading_block(tag: Tag) -> bool:
        """Return True when *tag* is or begins with a heading block.

        A heading block is an ``h1``–``h6`` element or a ``div`` carrying the
        ``mw-heading`` class.  A ``<section>`` counts when one of its direct
        children is such a heading block (not nested deeper), matching the
        section-wrapped heading rule.
        """
        if _HEADER_REGEX.match(tag.name):
            return True
        classes = frozenset(tag.get_attribute_list("class"))
        if "mw-heading" in classes:
            return True
        if tag.name == "section":
            for child in tag.children:
                if not isinstance(child, Tag):
                    continue
                if _HEADER_REGEX.match(child.name):
                    return True
                if "mw-heading" in frozenset(child.get_attribute_list("class")):
                    return True
            return False
        return False

    @staticmethod
    def _logical_next_starts_with_heading(ele: Tag) -> bool:
        """Return True if the next logical block starts with a heading.

        Considers direct significant siblings and, when *ele* is the last
        content element of enclosing ``<section>`` containers, the next
        sibling ``<section>`` that begins with a heading block.
        """
        nxt = WikiHtmlConverter._next_significant_sibling_tag(ele, following=True)
        if nxt is not None:
            return WikiHtmlConverter._tag_starts_with_heading_block(nxt)

        node: PageElement = ele
        while True:
            parent = node.parent
            if not isinstance(parent, Tag) or parent.name != "section":
                return False
            if (
                WikiHtmlConverter._next_significant_sibling_tag(node, following=True)
                is not None
            ):
                return False
            sect_nxt = WikiHtmlConverter._next_significant_sibling_tag(
                parent, following=True
            )
            if sect_nxt is None:
                node = parent
                continue
            return sect_nxt.name == "section" and (
                WikiHtmlConverter._tag_starts_with_heading_block(sect_nxt)
            )

    @staticmethod
    def _next_is_display_math_dl(ele: Tag) -> bool:
        """Return True if *ele*'s next content sibling is a display-math-only <dl>."""
        nxt = WikiHtmlConverter._content_sibling(ele, following=True)
        return nxt is not None and _is_display_formula_dl(nxt)

    def _handle_block_level(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle block-level elements with spacing suffix."""
        suffix = "\n\n" if self._in_table_cell(ele) else ""
        return _HandlerConfig(suffix=suffix)

    def _handle_div(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig | None:
        """Handle <div> elements.

        ``syntaxhighlight`` extension wrappers become fenced code blocks read
        from their ``data-mw`` payload outside table cells, and one inline
        ``<code>`` element inside a cell, where a fence would break the table;
        ``equation-box`` divs are delegated to :class:`TableConverter`;
        remaining classes get their own spacing and wrapper (see the branches
        below), and everything else is block-level.
        """
        if (syntaxhighlight := _syntaxhighlight_source(ele)) is not None:
            lang, source = syntaxhighlight
            if self._in_table_cell(ele):

                def _cell_code(strings: str) -> str:
                    """Render the extension source as inline code in a cell."""
                    # ``strings`` holds the highlighted ``<span>`` text, whose
                    # line breaks are gone, so the payload is the only source.
                    return _table_cell_code(source)

                return _HandlerConfig(full_result=True, process_strings=_cell_code)

            def _fence(strings: str) -> str:
                """Render the extension source as a fenced code block."""
                # The children of a highlighted block carry no line structure,
                # so ``strings`` is dropped in favour of the original source.
                # The fence outgrows any backtick run in the code so a literal
                # backtick sequence cannot close it early.
                delimiter = "```"
                while delimiter in source:
                    delimiter += "`"
                code = source.strip("\n")
                return f"{delimiter}{lang}\n{code}\n{delimiter}\n\n"

            return _HandlerConfig(full_result=True, process_strings=_fence)
        if "shortdescription" in classes:
            return _HandlerConfig(suffix="\n\n")
        if "theader" in classes:
            # Multi-image template headers (e.g. "Classical waves interfere.")
            # are block-level content that should be separated from the
            # following images by a paragraph break.  The template CSS
            # applies ``font-weight: bold`` to ``.theader``, so wrap with
            # Markdown bold markers.
            return _HandlerConfig(prefix="__", suffix="__\n\n")
        if "thumbcaption" in classes and not self._in_table_cell(ele):
            # Figure captions are block-level content: give them their own
            # ``> `` line (blank ``> `` separation from following siblings),
            # e.g. multi-image ``tmulti`` thumbnails with per-image captions.
            # Collapse <br/> line breaks to spaces so the caption stays on
            # one blockquote line.
            def process_strings_thumbcaption(strings: str) -> str:
                """Collapse newlines in thumbcaption to spaces."""
                return _collapse_whitespace(strings.replace("\n", " "))

            return _HandlerConfig(
                suffix="\n\n", process_strings=process_strings_thumbcaption
            )
        if "portal-bar" in classes:
            # Portal-bar divs (e.g. the "Portals" section at the bottom of
            # Wikipedia articles) should render as a blockquote so each line
            # is visually distinct from surrounding content.
            def _blockquote_wrap(strings: str) -> str:
                """Wrap each non-empty line in '> ' for blockquote output."""
                lines = strings.strip().split("\n")
                result: list[str] = []
                for line in lines:
                    stripped = line.strip()
                    result.append(f"> {stripped}" if stripped else ">")
                return "\n".join(result)

            return _HandlerConfig(suffix="\n\n", process_strings=_blockquote_wrap)
        if "equation-box" not in classes:
            return self._handle_block_level(ele, classes)

        # Delegate equation-box rendering to the equation-box module.
        return table_equation.handle_equation_box(ele, self._soup, self._names_map)

    def _handle_figcaption(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render ``<figcaption>`` as block-level caption content."""
        return _HandlerConfig(suffix="" if self._in_table_cell(ele) else "\n\n")

    def _handle_dl(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <dl> definition lists, one row per line."""
        # Join sibling rows with "\n" instead of the default "" so that each
        # <dd>/<dt> (e.g. a sole-math row) stays on its own line.  Whitespace-
        # only text between rows is dropped first, otherwise it would join as
        # empty strings and produce stray blank lines (changing single-row
        # output).  Keep the current no-joiner behavior inside table cells.
        in_table = self._in_table_cell(ele)
        in_list = self._in_list_item(ele)
        # An unwrapped col-begin layout table keeps its cell <dl>s as direct
        # children of a <div class="col-begin"> (see
        # table_normalize._transform_col_begin_table).  There, separate every
        # dt/dd child with a blank line so each term and description is its own
        # paragraph in single-column reading order.  Scoped to that container:
        # ordinary definition lists keep the single-newline row joiner below.
        in_col_begin = (
            not in_table and not in_list and self._in_col_begin_container(ele)
        )
        # Inside a list item, join <dd> children inline with <p> separator
        # so the list item stays on one line.  Outside a list, use newlines.
        joiner = "" if in_table else (" <p> " if in_list else "\n")
        if in_col_begin:
            joiner = "\n\n"
        prefix = ""
        if joiner:
            for child in tuple(ele.children):
                if isinstance(child, NavigableString) and not child.strip():
                    child.extract()
        # Terminate the block with a blank line like <p> does, so a sole-math
        # <dd> row is symmetric (blank line before and after).  Inside a list
        # item, however, the <dl> is inline content of the <li>: use the cell-
        # internal ``<p>`` separator so the <li> stays on one line (e.g. a
        # citation whose reference text spans a definition list).  The
        # separator already supplies the space, so drop any leading whitespace
        # on the text node that follows the <dl> to avoid a double space.
        if in_table:
            suffix = ""
        elif in_list:
            # The <dl> is inline content of the <li>: use the cell-internal
            # ``<p>`` separator so the <li> stays on one line.  The separator
            # already supplies a space; if the text node that follows the <dl>
            # also carries a leading space (preserved by the inline-string
            # handler), drop the suffix's trailing space to avoid a double
            # space.  Otherwise keep the trailing space so the separator is not
            # collapsed into the following text.
            nxt = ele.next_sibling
            if isinstance(nxt, NavigableString) and str(nxt)[:1] in " \t\n\r\x0b\x0c":
                suffix = " <p>"
            else:
                suffix = " <p> "
            # Drop the trailing separator when no content follows inside the
            # list item.
            sib = ele.next_sibling
            has_following_content = False
            while sib is not None:
                if isinstance(sib, NavigableString):
                    if sib.strip():
                        has_following_content = True
                        break
                elif isinstance(sib, Tag):
                    if sib.name not in {"link", "style"}:
                        has_following_content = True
                        break
                sib = sib.next_sibling
            if not has_following_content:
                suffix = ""
            # A continuation <dl> after content in the same list item must be
            # separated from that content (e.g. flattened leaf items render
            # "text. <p> continuation").  Display-math-only <dl> keeps its
            # indented block-math prefix.
            if _is_display_formula_dl(ele):
                prefix = f" <p> {_DL_INDENT}"
            else:
                sib = ele.previous_sibling
                while sib is not None:
                    if isinstance(sib, NavigableString):
                        if sib.strip():
                            prefix = " <p> "
                            break
                    elif isinstance(sib, Tag):
                        if sib.name not in {"link", "style"}:
                            prefix = " <p> "
                            break
                    sib = sib.previous_sibling
                else:
                    prefix = ""
        else:
            suffix = "\n\n"
            # When a <dl> follows a </li> or </ul>/</ol>, the preceding content
            # was inline inside a list item.  Join this <dl> inline with <p>
            # separator instead of creating a block break.
            prev = self._content_sibling(ele, following=False)
            if prev is not None and prev.name in {"li", "ul", "ol"}:
                joiner = " <p> "
                prefix = " <p> "
                suffix = " "
                # A display-formula continuation after a list stays with the
                # last list item, so keep the indented block-math formatting
                # used for display formulas inside list items.
                if _is_display_formula_dl(ele):
                    nxt = ele.next_sibling
                    if (
                        isinstance(nxt, NavigableString)
                        and str(nxt)[:1] in " \t\n\r\x0b\x0c"
                    ):
                        suffix = " <p>"
                    else:
                        suffix = " <p> "
                    prefix = f" <p> {_DL_INDENT}"
            # When a display-math-only <dl> follows a <p>, join inline
            # with <p> separator instead of creating a block break.
            elif _is_display_formula_dl(ele):
                prev = self._content_sibling(ele, following=False)
                if prev is not None and prev.name == "p":
                    prefix = f" <p> {_DL_INDENT} "
                    # Each <dd> row of a multi-row <dl> is its own equation,
                    # so keep them on separate lines rather than letting the
                    # "\n" joiner collapse them into one soft-wrapped line.
                    if len(ele.find_all("dd", recursive=False)) > 1:
                        joiner = _MATH_DL_ROW_SEPARATOR
                    # Check if the next logical block starts with a heading —
                    # headings must be separated by a blank line, not joined
                    # inline with <p>.  This includes headings that begin the
                    # next sibling <section>.
                    if self._logical_next_starts_with_heading(ele):
                        suffix = "\n\n"
                    else:
                        suffix = " <p> "
        return _HandlerConfig(joiner=joiner, prefix=prefix, suffix=suffix)

    def _handle_p(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render a <p> paragraph with appropriate spacing."""

        def process(strings: str) -> str:
            """Collapse whitespace runs in paragraph text."""
            return _collapse_whitespace(strings)

        in_table = self._in_table_cell(ele)
        prefix = "" if in_table else "\n"
        # A paragraph boundary inside a table cell keeps the source structure:
        # the two paragraphs join with the `` <p> `` separator, which is what
        # ``process_table_cell`` already emits between cell lines.  Display
        # math is the exception: it joins the prose above it with no separator.
        prev_sibling = self._content_sibling(ele, following=False)
        if (
            in_table
            and isinstance(prev_sibling, Tag)
            and prev_sibling.name == "p"
            and _paragraph_has_prose(ele)
            and _paragraph_has_prose(prev_sibling)
        ):
            prefix = " <p> "
        suffix = "" if in_table else "\n\n"

        # Bold-only paragraphs (e.g., "See also" category headers) trigger
        # MD036 (no-emphasis-as-heading).  Suppress per-line rather than
        # converting to a heading, preserving the original bold rendering.
        # The comment must be on the immediately preceding line (no blank line
        # between comment and content) for markdownlint to apply the suppression.
        if not in_table and self._sole_bold_child(ele) is not None:
            prefix = "\n<!-- markdownlint-disable-next-line MD036 -->\n"

        # Display math after a list: when a <p> containing only display math
        # follows a </ul>, join it to the last list item on the same line
        # instead of creating a separate paragraph.
        if not in_table and _is_display_math_only(ele):
            prev = ele.find_previous_sibling()
            while isinstance(prev, Tag) and prev.name in {"ul", "ol"}:
                prefix = " "
                suffix = ""
                break
            else:
                prev = None
            if prev is None:
                pass  # no list sibling found, keep default prefix

        # When a <p> follows a display-math-only <dl> (which uses " <p> " as
        # its suffix), strip the prefix newline so the content joins inline.
        if not in_table and prefix == "\n":
            prev = self._content_sibling(ele, following=False)
            if (
                prev is not None
                and _is_display_formula_dl(prev)
                and _dl_follows_p(prev)
            ):
                if not self._logical_next_starts_with_heading(prev):
                    prefix = ""

        # When a <p> is followed by a display-math-only <dl>, suppress the
        # blank line so the <dl> joins inline with <p> separator.
        if not in_table and suffix == "\n\n":
            if self._next_is_display_math_dl(ele):
                suffix = ""

        return _HandlerConfig(prefix=prefix, suffix=suffix, process_strings=process)

    def _handle_code(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render inline <code> with backtick markers."""

        def process(strings: str) -> str:
            """Wrap code text in backtick delimiters."""
            delimiter = "`"
            while delimiter in strings:
                delimiter += "`"
            if strings.startswith("`") or strings.endswith("`"):
                strings = f" {strings} "
            return f"{delimiter}{strings}{delimiter}"

        return _HandlerConfig(process_strings=process)

    @staticmethod
    def _math_outer_span(math_ele: Tag) -> Tag | None:
        """Return the ``mwe-math-element`` wrapper around a ``<math>`` tag.

        Newer Parsoid markup puts that class on the ``<math>`` element itself,
        in which case the ``<math>`` is its own wrapper.
        """
        parent: PageElement | None = math_ele
        while parent is not None:
            if isinstance(parent, Tag):
                class_str = " ".join(parent.get_attribute_list("class"))
                if "mwe-math-element" in class_str:
                    return parent
            parent = parent.parent
        return None

    @staticmethod
    def _following_punctuation_sibling(outer_span: Tag) -> str:
        """Return ``.`` or ``,`` when the next substantive sibling is punct-only."""
        sibling: PageElement | None = outer_span.next_sibling
        while isinstance(sibling, NavigableString) and not sibling.strip():
            sibling = sibling.next_sibling
        if isinstance(sibling, NavigableString):
            stripped = sibling.strip()
            if stripped in {".", ","}:
                return stripped
        return ""

    @staticmethod
    def _decompose_punctuation_sibling(outer_span: Tag) -> None:
        """Remove a punct-only text sibling immediately following *outer_span*."""
        sibling: PageElement | None = outer_span.next_sibling
        while isinstance(sibling, NavigableString) and not sibling.strip():
            sibling = sibling.next_sibling
        if isinstance(sibling, NavigableString):
            stripped = sibling.strip()
            if stripped in {".", ","}:
                sibling.extract()

    @staticmethod
    def _substantive_child_count(container: Tag) -> int:
        """Count non-whitespace children of *container*."""
        return sum(
            1
            for child in container.children
            if not (isinstance(child, NavigableString) and not child.strip())
        )

    @staticmethod
    def _contains_display_environment(alt_text: str) -> bool:
        """Return whether *alt_text* closes a known display math environment."""
        return any(rf"\end{{{env}}}" in alt_text for env in _DISPLAY_MATH_ENVIRONMENTS)

    @staticmethod
    def _qualifies_for_external_punct_absorption(
        container: Tag, outer_span: Tag, alt_text: str
    ) -> bool:
        """Return whether external punct after *outer_span* should be absorbed."""
        if not WikiHtmlConverter._following_punctuation_sibling(outer_span):
            return False
        if WikiHtmlConverter._substantive_child_count(container) != 2:
            return False
        if container.name in _DISPLAY_MATH_CONTAINERS:
            return True
        if (
            container.name == "dd"
            and isinstance(container.parent, Tag)
            and _is_display_formula_dl(container.parent)
        ):
            return True
        return WikiHtmlConverter._contains_display_environment(alt_text)

    @staticmethod
    def _inject_external_punctuation(alt_text: str, punct: str) -> str:
        """Insert ``\\,`` + *punct* inside display envs or at end of *alt_text*."""
        suffix = R"\," + punct
        best_idx = -1
        for env in _DISPLAY_MATH_ENVIRONMENTS:
            end_token = rf"\end{{{env}}}"
            idx = alt_text.rfind(end_token)
            if idx > best_idx:
                best_idx = idx
        if best_idx >= 0:
            return alt_text[:best_idx].rstrip() + suffix + alt_text[best_idx:]
        return alt_text.rstrip() + suffix

    @staticmethod
    def _math_sibling_container(math_ele: Tag) -> Tag | None:
        """Return the element whose substantive children drive inline/block classification."""
        outer_span = WikiHtmlConverter._math_outer_span(math_ele)
        if outer_span is not None:
            container: PageElement | None = outer_span.parent
            # Newer Parsoid markup puts ``mwe-math-element`` on the ``<math>``
            # itself, inside a bare ``mwe-math-mathml-a11y`` span.  That span
            # is a rendering artifact around the math, not a prose container,
            # so classify by its parent instead.
            while isinstance(container, Tag) and (
                "mwe-math-mathml-a11y" in container.get_attribute_list("class")
            ):
                container = container.parent
            while isinstance(
                container, Tag
            ) and WikiHtmlConverter._is_math_only_emphasis(container):
                container = container.parent
            return container if isinstance(container, Tag) else None
        parent: PageElement | None = math_ele.parent
        if not isinstance(parent, Tag):
            return None
        for _ in range(2):
            parent = parent.parent
            if not isinstance(parent, Tag):
                return None
        while isinstance(parent, Tag) and WikiHtmlConverter._is_math_only_emphasis(
            parent
        ):
            parent = parent.parent
        return parent

    @staticmethod
    def _is_inline_math(ele: Tag, *, alt_text: str = "") -> bool:
        """Determine if a <math> element should use inline $ delimiters.

        Wikipedia has moved the inline/display marker between HTML revisions:
        older markup tags the ``<math>`` parent span
        (``mwe-math-mathml-inline`` / ``mwe-math-mathml-display``), while
        newer Parsoid markup tags the outer ``mwe-math-element`` wrapper
        (``mwe-math-element-inline`` / ``mwe-math-element-block``) and leaves
        the parent span as ``mwe-math-mathml-a11y``.  Clipboard/Safari markup
        puts the outer class on the ``<math>`` element itself.  Consult all
        three, treating an explicit outer block marker as decisive.
        """
        parent = ele.parent
        outer_span = WikiHtmlConverter._math_outer_span(ele)
        outer_classes = (
            frozenset(outer_span.get_attribute_list("class"))
            if isinstance(outer_span, Tag)
            else frozenset()
        )
        if "mwe-math-element-block" in outer_classes:
            return False
        parent_classes = str(parent.get("class", "")) if parent is not None else ""
        inline_marked = (
            "inline" in parent_classes or "mwe-math-element-inline" in outer_classes
        )
        if not inline_marked:
            return False
        container = WikiHtmlConverter._math_sibling_container(ele)
        if not isinstance(container, Tag):
            return False
        if (
            outer_span is not None
            and WikiHtmlConverter._qualifies_for_external_punct_absorption(
                container, outer_span, alt_text
            )
        ):
            return False
        # Merged multi-part math retains the inline classification.
        if outer_span is not None and outer_span.get("data-merged-inline") is not None:
            return True
        return WikiHtmlConverter._substantive_child_count(container) > 1

    @staticmethod
    def _strip_trailing_punctuation(text: str) -> tuple[str, str]:
        """Strip . or , from the end of inline math, preserving \\,."""
        suffix = ""
        for char in ".,":
            if text.endswith(R"\,"):
                continue
            if text.endswith(char):
                suffix += text[-1]
                text = text[:-1]
        return text.rstrip(), suffix

    @staticmethod
    def _prepare_math_alttext(raw: str) -> str:
        """Strip Wikipedia math wrappers from an ``alttext`` attribute value."""
        alt_text = str(raw).strip()
        for _prefix in (R"{\displaystyle", R"{\textstyle"):
            if alt_text.startswith(_prefix):
                alt_text = alt_text.removeprefix(_prefix).lstrip()
                alt_text = alt_text.removesuffix(R"}")
                break
        if alt_text.endswith(R"\ "):
            alt_text += "{}"
        else:
            alt_text = alt_text.rstrip()
        return alt_text

    @staticmethod
    def _normalize_external_math_punctuation(container: Tag) -> None:
        """Absorb external punct into ``alttext`` before the children render."""
        for child in list(container.children):
            if not isinstance(child, Tag):
                continue
            class_str = " ".join(child.get_attribute_list("class"))
            if "mwe-math-element" not in class_str:
                continue
            outer_span = child
            if outer_span.name == "math":
                math = outer_span
            else:
                math = outer_span.find("math")
            if not isinstance(math, Tag):
                continue
            raw_alttext = math.get("alttext")
            if not raw_alttext:
                continue
            alt_text = WikiHtmlConverter._prepare_math_alttext(str(raw_alttext))
            if not WikiHtmlConverter._qualifies_for_external_punct_absorption(
                container, outer_span, alt_text
            ):
                continue
            punct = WikiHtmlConverter._following_punctuation_sibling(outer_span)
            if not punct:
                continue
            math["alttext"] = WikiHtmlConverter._inject_external_punctuation(
                alt_text, punct
            )
            WikiHtmlConverter._decompose_punctuation_sibling(outer_span)
            if (
                container.name == "dd"
                and isinstance(container.parent, Tag)
                and container.parent.name == "dl"
                and _dl_follows_p(container.parent)
            ):
                container.parent["data-dl-display-math-join"] = ""

    @staticmethod
    def _escape_flashcard_delimiters(text: str) -> str:
        """Insert spaces around flashcard and LaTeX delimiters inside math."""
        text = (
            text.replace(":@:", ": @ :")
            .replace("?@?", "? @ ?")
            .replace("{@{", "{ @ {")
            .replace("}@}", "} @ }")
        )
        while True:
            new_text = text.replace("{{", "{ {").replace("}}", "} }")
            if new_text == text:
                break
            text = new_text
        return text

    def _handle_math(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Render <math> elements with LaTeX delimiters."""
        prefix = suffix = ""
        if alt_text := ele.get("alttext"):
            alt_text = self._prepare_math_alttext(str(alt_text))
            alt_text = self._escape_flashcard_delimiters(alt_text)
            # Workaround for KaTeX 0.16.21 (bundled in VS Code's markdown-math
            # extension): \! and \negthinspace before _/^ trigger an "unknown
            # group type: 'internal'" ParseError.  \mkern-3mu renders
            # identically and is handled correctly by all KaTeX versions.
            # Can remove once VS Code upgrades past KaTeX 0.16.21.
            alt_text = re.sub(
                r"\\(?:\!|negthinspace)(?=[_^])", r"\\mkern-3mu", alt_text
            )

            inline = self._is_inline_math(ele, alt_text=alt_text)
            prefix, suffix = (
                "$" if inline else "$$",
                "$" if inline else "$$",
            )

            if inline:
                alt_text, punct = self._strip_trailing_punctuation(alt_text)
                if punct:
                    outer = self._math_outer_span(ele) or ele
                    boundary: PageElement = outer
                    a11y = outer.parent
                    if isinstance(a11y, Tag) and (
                        "mwe-math-mathml-a11y" in a11y.get_attribute_list("class")
                    ):
                        boundary = a11y
                    next_text = ""
                    sib: PageElement | None = boundary.next_sibling
                    while sib is not None:
                        if isinstance(sib, NavigableString):
                            next_text = str(sib)
                            break
                        if isinstance(sib, Tag):
                            sib_classes = sib.get_attribute_list("class")
                            if (
                                sib.name == "mjx-container"
                                or "mwe-math-mathml-a11y" in sib_classes
                            ):
                                sib = sib.next_sibling
                                continue
                        break
                    first = next_text[:1]
                    if ("a" <= first.lower() <= "z") or ("0" <= first <= "9"):
                        punct = f"{punct} "
                suffix += punct
                # Prevent trailing \ from escaping closing $ delimiter.
                # After _strip_trailing_punctuation + rstrip, a trailing
                # LaTeX space command (e.g. \ .) becomes bare \. The space
                # restores \  so $ closes the math instead of becoming \$.
                if alt_text.endswith("\\"):
                    alt_text += " "

            ele.clear()
            ele.append(alt_text)
            # Bypass NavigableString processing which would strip the trailing
            # space needed to prevent \\ from escaping the closing $ delimiter.
            _alt = alt_text
            return _HandlerConfig(
                prefix=prefix,
                suffix=suffix,
                process_strings=lambda s, _a=_alt: _a,
            )

        return _HandlerConfig(prefix=prefix, suffix=suffix)

    def _list_prefix_suffix(
        self,
        ele: Tag,
        classes: frozenset[str],
        list_stack: tuple[int, ...],
        *,
        references_override: bool = False,
    ) -> tuple[str, str]:
        """Compute prefix/suffix for list items based on nesting level."""
        if self._in_table_cell(ele):
            is_sub_list = any(
                isinstance(p, Tag) and p.name == "li" for p in ele.parents
            )
            if is_sub_list or (references_override and "references" in classes):
                if references_override and "references" in classes:
                    prefix = ""
                elif list_stack:
                    prefix = "\n"
                else:
                    prefix = "\n\n"
                suffix = ""
            else:
                prefix = ""
                suffix = ""
        else:
            if references_override and "references" in classes:
                prefix = ""
            elif list_stack:
                prefix = "\n"
            else:
                prefix = "\n\n"
            suffix = "\n\n"
        # When a list follows a display-math-only <p> (which was joined to
        # the previous list), reduce the prefix from "\n\n" to "\n" so
        # there is no blank line between the equation and the next list.
        if prefix == "\n\n" and not self._in_table_cell(ele):
            prev = self._content_sibling(ele, following=False)
            if prev is not None and _is_display_math_only(prev):
                prefix = "\n"
            # When a list follows a <dl> that was joined inline with the
            # preceding list (the <dl> is between two lists), reduce the
            # prefix to avoid an extra blank line.
            elif prev is not None and prev.name == "dl":
                dl_prev = self._content_sibling(prev, following=False)
                if dl_prev is not None and dl_prev.name in {"ul", "ol"}:
                    prefix = "\n"
        return prefix, suffix

    def _handle_ol(
        self,
        ele: Tag,
        classes: frozenset[str],
        list_stack: tuple[int, ...],
    ) -> _HandlerConfig:
        """Handle ordered list <ol> elements."""
        prefix, suffix = self._list_prefix_suffix(
            ele, classes, list_stack, references_override=True
        )
        return _HandlerConfig(
            prefix=prefix,
            suffix=suffix,
            list_stack=(*list_stack, 0),
        )

    def _handle_inline_list(
        self, ele: Tag, classes: frozenset[str]
    ) -> _HandlerConfig | None:
        """Handle list elements rendered as inline content (e.g. portalbox)."""
        if ele.name != "ul":
            return None

        # Insert space between adjacent markdown constructs (e.g.,
        # ``![icon](url)[link](url)``) that lack whitespace separation.
        _ADJACENT_RE = re.compile(r"\)(?=\[)")

        def process(strings: str) -> str:
            """Strip list prefixes and join portal items inline."""
            lines = [line.strip() for line in strings.split("\n")]
            parts = [
                line.removeprefix("- ").removeprefix("* ") for line in lines if line
            ]
            # Separate portal items with a blank line so each renders on its
            # own ``> `` line inside a blockquote (e.g. the "see also" box).
            return _ADJACENT_RE.sub(r"\g<0> ", "\n\n".join(parts))

        return _HandlerConfig(process_strings=process)

    def _handle_ul(
        self,
        ele: Tag,
        classes: frozenset[str],
        list_stack: tuple[int, ...],
    ) -> _HandlerConfig:
        """Handle unordered list <ul> elements."""
        prefix, suffix = self._list_prefix_suffix(ele, classes, list_stack)
        return _HandlerConfig(
            prefix=prefix,
            suffix=suffix,
            list_stack=(*list_stack, -1),
        )

    def _handle_li(
        self,
        ele: Tag,
        classes: frozenset[str],
        list_stack: tuple[int, ...],
    ) -> _HandlerConfig:
        """Handle list item <li> elements."""
        if "gallerybox" in classes:

            def process(strings: str) -> str:
                """Wrap gallery item content in blockquote markers."""
                parts = strings.strip().split("\n\n", 1)
                lines: list[str] = []
                for i, part in enumerate(parts):
                    if i > 0:
                        lines.append(">")
                    for line in part.strip().split("\n"):
                        lines.append(f"> {line}")
                return "\n".join(lines)

            return _HandlerConfig(
                prefix="",
                suffix="\n",
                joiner="\n",
                process_strings=process,
            )

        item = list_stack[-1] if list_stack else -1
        li_suffix = "\n"
        if item >= 1:
            prefix = f"{_cfg._LIST_INDENT * (len(list_stack) - 1)}{item}. "
            if str(ele.get("id", "")).startswith("cite_"):
                group = next(
                    (
                        str(parent.get("data-mw-group"))
                        for parent in ele.parents
                        if parent.name == "ol" and parent.get("data-mw-group")
                    ),
                    None,
                )
                name = group or "ref"

                def process(strings: str, item: int = item, name: str = name) -> str:
                    """Process citation list items with anchor markers."""
                    strings = strings.lstrip("\t\n\r\x0b\x0c \xa0")
                    try:
                        idx = strings.index("\n")
                    except ValueError:
                        idx = len(strings)
                    return f'{strings[:idx]} <a id="^{name}-{item}"></a>^{name}-{item}{strings[idx:].rstrip()}'

                return _HandlerConfig(
                    prefix=prefix,
                    suffix=li_suffix,
                    process_strings=process,
                )

            def process(strings: str) -> str:
                """Strip leading formatting whitespace from list text."""
                return strings.lstrip("\t\n\r\x0b\x0c \xa0")

            return _HandlerConfig(
                prefix=prefix,
                suffix=li_suffix,
                process_strings=process,
            )
        else:
            # Check if this <li> has nested lists — if so, don't flatten
            has_nested_list = ele.find("ul") is not None or ele.find("ol") is not None

            def process(strings: str, _nested: bool = has_nested_list) -> str:
                """For leaf list items, flatten multiline content to one line:
                paragraph separators (\n\n) become <p>, remaining newlines
                become spaces.  Nested lists are left untouched."""
                if _nested:
                    return strings.strip(" \t\n\r\x0b\x0c")
                s = strings.strip(" \t\n\r\x0b\x0c")
                # Paragraph separators (\n\n blocks) become <p>
                s = re.sub(r"\n\s*\n+", " <p> ", s)
                # Remaining single newlines become spaces
                s = re.sub(r"\n+", " ", s)
                # Collapse runs of spaces
                s = re.sub(r" {2,}", " ", s)
                return s.strip()

            return _HandlerConfig(
                prefix=f"{_cfg._LIST_INDENT * (len(list_stack) - 1)}- ",
                suffix=li_suffix,
                process_strings=process,
            )

    def _handle_cite(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <cite> citation elements."""
        prefix = ""
        if ele_id := ele.get("id"):
            ele_id = str(ele_id).replace("_", " ")
            prefix = f'<a id="{ele_id}"></a> '
        return _HandlerConfig(prefix=prefix)

    @staticmethod
    def _is_in_equation_box(ele: Tag) -> bool:
        """Return True if *ele* is nested inside a ``div.equation-box``."""
        parent = ele.parent
        while isinstance(parent, Tag):
            if parent.name == "div" and "equation-box" in parent.get_attribute_list(
                "class"
            ):
                return True
            parent = parent.parent
        return False

    def _handle_table(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig | None:
        """Handle <table> elements, integrating caption as a header row.

        A standalone ``numblk`` table (a sibling of an equation-box div, not
        a descendant) is rendered as a two-column equation table via
        ``TableConverter.handle_standalone_numblk``.  A table with no
        ``<tbody>`` never reaches ``handle_tbody``, so it gets the same cell
        normalization and ``<th>``-less header treatment here.
        """
        if "numblk" in classes and not WikiHtmlConverter._is_in_equation_box(ele):
            return TableConverter.handle_standalone_numblk(
                ele, self._soup, self._names_map
            )

        if "col-begin" in classes:
            # Borderless multi-column definition-list layout.  Unwrap the
            # table into plain <dl> blocks and let normal block child
            # conversion render them in single-column reading order.
            table_normalize._transform_col_begin_table(ele)
            return None

        if "numblk" not in classes and ele.find("tbody", recursive=False) is None:
            table_normalize._flatten_nested_tables(ele, self._soup)
            table_normalize._normalize_table_cells(ele, self._soup)
            table_normalize._ensure_th_less_header_row(ele, self._soup)

        return TableConverter.handle_table(ele, classes, self._soup)

    def _handle_tbody(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <tbody> table body elements."""
        return TableConverter.handle_tbody(
            ele,
            classes,
            self._soup,
            names_map=self._names_map,
        )

    def _handle_thead(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <thead> table head elements."""
        return TableConverter.handle_thead(ele, classes, self._soup)

    def _handle_tr(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <tr> table row elements."""
        return TableConverter.handle_tr(ele, classes, self._soup)

    def _handle_td(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Dispatch <td> table cell elements."""
        return TableConverter.handle_td(ele, classes, self._soup)

    def _handle_th(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Dispatch <th> table header cell elements."""
        return TableConverter.handle_th(ele, classes, self._soup)

    def _process_archive_url(self, src: str) -> str:
        """Resolve a media URL to a local archive path."""
        src_url = _strip_url_query(_cfg._WIKI_HOST_URL.join(URL(str(src))))
        src_url_str = str(src_url)
        for regex, formats in _cfg._ARCHIVE_REGEXES.items():
            if not (match := regex.search(src_url.human_repr())):
                continue
            to_archive = unquote(match[1])
            to_archive = pathvalidate.sanitize_filename(
                to_archive, platform="windows", replacement_text="_"
            )
            self._out_to_archive.add(formats[0].format(to_archive))
            src_url_str = quote(formats[1].format(to_archive.replace("_", " ")))
        return src_url_str

    def _derive_media_alt(self, *, ele: Tag, explicit_alt: str | None = None) -> str:
        """Derive alt text for a media embed — the canonical image mechanism.

        1. Prefer ``explicit_alt`` (the element's ``alt`` attribute) when non-empty.
        2. Otherwise fall back to the uploaded filename: ``File:<name>`` with
           underscores→spaces, or an ``image_metadata`` description when present.
        3. Markdown-escape the label; for a description, balance brackets instead.
        4. Normalize non-empty paragraphs (``\\n\\n`` → `` <p> ``) and line
           breaks (``\\n`` → `` <br/> ``).
        """
        alt = (explicit_alt or "").strip()
        if not alt:
            filename = _get_image_filename(ele)
            if not filename:
                return ""
            file_title = f"File:{filename}"
            if desc := self._image_metadata.get(file_title, ""):
                alt = desc
            else:
                alt = file_title
            if filename and file_title in self._image_metadata:
                alt = _balance_brackets(alt)
            else:
                alt = _cfg._MARKDOWN_ESCAPE_REGEX.sub(lambda m: Rf"\{m[0]}", alt)
        else:
            alt = _cfg._MARKDOWN_ESCAPE_REGEX.sub(lambda m: Rf"\{m[0]}", alt)
        paragraphs = [paragraph for paragraph in alt.split("\n\n") if paragraph]
        alt = (" <p> ".join(paragraphs)).strip()
        alt = alt.replace("\n", " <br/> ")
        return alt

    def _build_media_config(
        self,
        *,
        ele: Tag,
        src: str,
        embed: bool,
        explicit_alt: str | None = None,
    ) -> _HandlerConfig:
        """Build a handler config that emits a media link/embed.

        Alt text is derived here via ``_derive_media_alt`` — never by the caller —
        so every media embed (image, video, audio) applies the canonical mechanism.
        """
        text = self._derive_media_alt(ele=ele, explicit_alt=explicit_alt).strip()
        src_url_str = self._process_archive_url(str(src))
        link = f"{'!' if embed else ''}[{text}]({src_url_str})"
        return _HandlerConfig(
            suffix="" if _in_inline_context(ele) else "\n\n",
            process_strings=lambda _strings: link,
        )

    @classmethod
    def _play_anchor_is_redundant(cls, ele: Tag) -> bool:
        """Whether *ele* is a play-button anchor whose player renders the file.

        Mirrors ``_handle_video``'s src resolution: the anchor is redundant
        only when its nearest ``mw-tmh-player`` ancestor holds a ``<video>``
        whose src resolves (``resource``, ``data-mwtitle``, a ``<source>``
        child, or ``poster``) — that embed already emits the media link.  A
        bare ``<audio>`` element never dispatches to a media handler, so it
        does not count: for audio-only players the anchor stays the only
        carrier and must keep its link.
        """
        player = ele.find_parent(class_="mw-tmh-player")
        if player is None:
            return False
        for video in player.find_all("video"):
            if (
                video.get("resource") is not None
                or video.get("data-mwtitle") is not None
                or video.get("poster") is not None
            ):
                return True
            source = next(
                (child for child in video.find_all("source", recursive=False)),
                None,
            )
            if source is not None and (source.get("resource") or source.get("src")):
                return True
        return False

    def _handle_audio(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <audio> media elements.

        A play-button anchor inside an ``mw-tmh-player`` container is a UI
        overlay: when the container's ``<video>`` already renders the file as
        an embed, the anchor must not emit a duplicate link.  Any other
        carrier (audio-only players, players without a resolvable video)
        keeps its link.
        """
        if (src := ele.get("href")) is None:
            return _HandlerConfig()
        if (
            ele.name == "a"
            and "mw-tmh-player" not in classes
            and self._play_anchor_is_redundant(ele)
        ):
            return _HandlerConfig()
        return self._build_media_config(
            ele=ele,
            src=str(src),
            embed="mw-tmh-player" in classes,
        )

    def _handle_image(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <img> image elements with download and link."""
        if (src := ele.get("src")) is None:
            return _HandlerConfig()
        return self._build_media_config(
            ele=ele,
            src=str(src),
            embed=True,
            explicit_alt=str(ele.get("alt", "")),
        )

    def _handle_video(self, ele: Tag, classes: frozenset[str]) -> _HandlerConfig:
        """Handle <video> media elements, routing through the shared helper."""
        if (resource := ele.get("resource")) is not None:
            src = str(resource)
        elif (data_mwtitle := ele.get("data-mwtitle")) is not None:
            src = f"/wiki/File:{data_mwtitle}"
        else:
            source = next((c for c in ele.find_all("source", recursive=False)), None)
            if source is not None:
                src = str(source.get("resource") or source.get("src"))
            elif (poster := ele.get("poster")) is not None:
                src = str(poster)
            else:
                return _HandlerConfig()
        return self._build_media_config(ele=ele, src=src, embed=True)

    def _resolve_link_from_title(
        self,
        title: str,
        to_fragment: str,
        classes: frozenset[str],
    ) -> _HandlerConfig | None:
        """Resolve a link from its title attribute.

        Returns a ``_HandlerConfig`` for the resolved link, or ``None``
        if the title should be ignored (e.g. redlinks to non-existent pages).
        """
        info = self._redirect_map.get(title, _RedirectInfo(to=title))
        to = info.to
        if not to_fragment:
            to_fragment = info.tofragment

        def _process_link_text(s: str) -> str:
            """Strip and flatten link display text."""
            return s.strip().replace("\n", " <br/> ")

        if url_format := next(
            (
                (format, to[len(prefix) :])
                for prefix, format in _cfg._PRESERVED_PAGE_PREFIXES.items()
                if to.startswith(prefix)
            ),
            None,
        ):
            return _HandlerConfig(
                prefix="[",
                suffix=(
                    f"]"
                    f"({url_format[0].format(f'{quote(url_format[1])}{to_fragment and "#"}{quote(to_fragment, safe="")}')})"
                ),
                process_strings=_process_link_text,
            )
        if "extiw" in classes:
            lang_code, extiw_page = to.split(":", 1)
            lang_code = str(convert(lang_code, to="ISO3")).casefold()
            from_filename = _fix_name_maybe(
                extiw_page,
                replace_underscores=True,
                names_map=self._names_map,
            )
            return _HandlerConfig(
                prefix="[",
                suffix=(
                    f"]"
                    f"(../{lang_code}/{_markdown_link_target(from_filename, self._normalise_fragment(to_fragment, same_page=False))})"
                ),
                process_strings=_process_link_text,
            )
        from_filename, to_filename = (
            _fix_name_maybe(
                title,
                replace_underscores=True,
                names_map=self._names_map,
            ),
            _fix_name_maybe(
                to,
                replace_underscores=True,
                names_map=self._names_map,
            ),
        )
        config = _HandlerConfig(
            prefix="[",
            suffix=(
                f"]"
                f"({_markdown_link_target(from_filename, self._normalise_fragment(to_fragment, same_page=False))})"
            ),
            process_strings=_process_link_text,
        )
        from_filename, to_filename = (
            _fix_stem(from_filename),
            _fix_stem(to_filename),
        )
        if from_filename != to_filename:
            folded_from = _fold_text(from_filename)
            for existing_from, existing_to in self._pending_redirects:
                if _fold_text(existing_from) != folded_from:
                    continue
                if existing_to != to_filename:
                    msg = (
                        f"conflicting redirect target for stems "
                        f"{existing_from!r} and {from_filename!r}: "
                        f"{existing_to!r} vs {to_filename!r}"
                    )
                    raise FileExistsError(msg)
                break
            else:
                self._pending_redirects.append((from_filename, to_filename))
        return config

    def _resolve_relative_link(self, href: str) -> str:
        """Resolve a relative ``./Page#fragment`` link to a Markdown target.

        Normalizes the stem to a proper filename and the fragment to
        match the anchor produced by ``_equation_reference_anchor``.
        Returns the resolved href string.
        """
        stem, _, raw_frag = href.partition("#")
        frag = self._decode_fragment(raw_frag)
        stem_name = _fix_name_maybe(
            stem.removeprefix("./"),
            replace_underscores=True,
            names_map=self._names_map,
        )
        # Same-page link: use fragment-only.
        normalized_page = (
            _fix_name_maybe(
                self._page_name,
                replace_underscores=True,
                names_map=self._names_map,
            )
            if self._page_name
            else None
        )
        same_page = bool(
            normalized_page and _fix_stem(stem_name) == _fix_stem(normalized_page)
        )
        new_frag = self._normalise_fragment(frag, same_page=same_page) if frag else ""
        if same_page:
            return f"#{_encode_fragment(new_frag)}" if new_frag else ""
        return (
            _markdown_link_target(stem_name, new_frag)
            if new_frag
            else _markdown_link_target(stem_name)
        )

    def _handle_anchor(
        self, ele: Tag, classes: frozenset[str]
    ) -> _HandlerConfig | None:
        """Handle ``<a>`` link elements."""
        # Bare anchors (<a id="math 7"></a>) with no href/title are
        # equation-reference anchors emitted by
        # table_equation._rewrite_equation_number_cell.
        # Preserve them as raw HTML so they survive conversion.
        if not ele.get("href") and not ele.get("title") and ele.get("id"):
            return _HandlerConfig(
                full_result=True,
                process_strings=lambda _: str(ele),
            )
        if (title := ele.get("title")) and title not in _cfg._BAD_TITLES:
            title = str(title)
            if "new" in classes:
                title = title.removesuffix(_cfg._PAGE_DOES_NOT_EXIST_SUFFIX)
            href = str(ele.get("href", ""))
            to_fragment = (
                self._decode_fragment(href.split("#", 1)[-1]) if "#" in href else ""
            )

            config = self._resolve_link_from_title(title, to_fragment, classes)
            if config is not None:
                return config
        elif ele_href := ele.get("href"):
            href = str(ele_href)
            if href.startswith(f"{_cfg._WIKI_HOST_URL}/wiki/") and "#" in href:
                href = _markdown_fragment(
                    self._normalise_fragment(
                        self._decode_fragment(href[href.index("#") + 1 :]),
                        same_page=True,
                    )
                )
            elif href.startswith("#") and len(href) > 1:
                href = _markdown_fragment(
                    self._normalise_fragment(
                        self._decode_fragment(href[1:]),
                        same_page=True,
                    )
                )
            elif href.startswith("./") and "#" in href:
                # Relative link with fragment (e.g. ./Special_relativity#math_3).
                href = self._resolve_relative_link(href)
            elif href.startswith("./"):
                # Relative link without fragment (e.g. ./Special_relativity).
                stem_name = _fix_name_maybe(
                    href.removeprefix("./"),
                    replace_underscores=True,
                    names_map=self._names_map,
                )
                href = _markdown_link_target(stem_name)

            def process(strings: str) -> str:
                """Collapse whitespace in anchor text."""
                return _collapse_whitespace(strings)

            if any(
                isinstance(p, Tag) and p.get("typeof") == "mw:File/Frameless"
                for p in ele.parents
            ) and any(
                isinstance(p, Tag) and "authority-control" in (p.get("class") or [])
                for p in ele.parents
            ):
                config = _HandlerConfig(
                    prefix="<!-- [",
                    suffix=f"]({href}) -->",
                    process_strings=process,
                )
            else:
                config = _HandlerConfig(
                    prefix="[",
                    suffix=f"]({href})",
                    process_strings=process,
                )
            return config

        return None

    """Tag handler registry: maps simple tag names to their handler methods.

    Tags in this dict require no extra parameters (no ``list_stack`` or
    ``seen_heading_texts``), so ``_dispatch`` calls the entry with
    ``self`` as the receiver.  The entries are the unbound methods, not their
    names: a mistyped entry then fails at import time, and the type checker
    sees every dispatch edge.  The table comes last in the class body because
    a ``def`` name is bound in that namespace only once it has executed.

    Dispatching through the class-body function object trades monkeypatch/
    subclass override for ``ty`` coverage: an entry can no longer be replaced
    at runtime on a per-instance basis, but every dispatch target is statically
    known and type-checked.  That tradeoff is intentional and stated here so
    a future change does not silently flip it.
    """
    _SIMPLE_TAG_HANDLERS: dict[
        str, Callable[["WikiHtmlConverter", Tag, frozenset[str]], _HandlerConfig | None]
    ] = {
        "big": _handle_big,
        "br": _handle_br,
        "cite": _handle_cite,
        "code": _handle_code,
        "div": _handle_div,
        "dl": _handle_dl,
        "figcaption": _handle_figcaption,
        "math": _handle_math,
        "p": _handle_p,
        "s": _handle_s,
        "span": _handle_span,
        "sub": _handle_sub,
        "sup": _handle_sup,
        "table": _handle_table,
        "tbody": _handle_tbody,
        "td": _handle_td,
        "th": _handle_th,
        "thead": _handle_thead,
        "tr": _handle_tr,
        "u": _handle_u,
        "video": _handle_video,
    }
