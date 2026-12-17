"""Conversion pipeline: preprocess → convert → postprocess.

This module orchestrates the full Wikipedia HTML-to-Markdown pipeline.
The pipeline has three logical phases:

1. **Preprocess** (``_preprocess_html``): the document-level HTML tree
   rewrites, run once before conversion.  ``_PREPROCESS_STEPS`` names each
   pass and fixes the order they run in.

2. **Convert** (``WikiHtmlConverter.convert``): walk the tree and emit
   Markdown text.  The walk performs a few in-place rewrites of its own;
   ``converter``'s module docstring says which, and new document-level
   cleanup belongs in preprocess instead.

3. **Postprocess** (``wiki_html_to_plaintext``): fix the Markdown text the
   walk produced — whitespace normalization, then the ``md_postprocess``
   and ``table_markdown`` passes.  That function's body is the order the
   passes run in, so read it there rather than a copy here.

Key functions:

- ``run_pipeline``: top-level entry point; resolves redirects, fetches
  image metadata, and delegates to ``wiki_html_to_plaintext``.
- ``wiki_html_to_plaintext``: converts a parsed HTML tree to Markdown,
  applying preprocessing, conversion, and postprocessing on a working
  copy so the caller's input is not mutated.
- ``_preprocess_html``: runs ``_PREPROCESS_STEPS`` over the tree.
"""

import copy
import re
from collections.abc import AsyncIterator, Callable, Mapping, MutableMapping, MutableSet
from contextlib import asynccontextmanager
from os import PathLike
from pathlib import PurePath

from aiohttp import ClientSession, TCPConnector
from aiohttp_retry import RetryClient
from aiohttp_retry.types import ClientType
from bs4 import BeautifulSoup, NavigableString, PageElement, Tag

from . import config as _cfg
from . import md_postprocess, table_equation, table_markdown
from .api import (
    _collect_image_filenames,
    _collect_link_titles,
    _load_redirect_cache,
    _resolve_image_metadata,
    _resolve_redirects,
)
from .converter import WikiHtmlConverter
from .inline_context import (
    _dd_display_formula_element,
    _is_display_formula_dl,
    _is_texhtml_formula_element,
    _significant_children,
)
from .latex import LatexConverter
from .template_config import _BLOCK_TAGS, _DISPLAY_MATH_CONTAINERS
from .types import _RedirectInfo
from .utils import _create_redirect_symlinks, _data_mw_payload

"""Exported names from this module."""
__all__ = ()


def _is_transparent_wrapper_span(tag: Tag) -> bool:
    """Return True if *tag* is a span that wraps content without rendering."""
    if tag.name != "span":
        return False
    classes = frozenset(tag.get_attribute_list("class"))
    return bool(
        classes <= {"nowrap", "mwe-math-element-inline", "mwe-math-mathml-inline"}
    )


def _unwrap_inline_math_span(tag: Tag) -> Tag | None:
    """If *tag* is a transparent span wrapping a single mwe-math-element,
    return the inner mwe-math-element span.  Otherwise return *tag* itself.
    """
    if not _is_transparent_wrapper_span(tag):
        return tag
    # Filter out whitespace and zero-width joiners (U+2060, U+FEFF, etc.).
    children = [
        c
        for c in tag.children
        if not isinstance(c, NavigableString)
        or c.strip().replace("\u2060", "").replace("\ufeff", "")
    ]
    if (
        len(children) == 1
        and isinstance(children[0], Tag)
        and "mwe-math-element" in " ".join(children[0].get_attribute_list("class"))
    ):
        return children[0]  # type: ignore[return-value]
    return tag


def _math_source_from_data_mw(math: Tag) -> str:
    """Return the TeX source Parsoid stored in *math*'s ``data-mw`` payload.

    Modern Parsoid HTML serialises the extension invocation as JSON in
    ``data-mw`` and leaves the ``<math>`` element without ``alttext``, which
    is where legacy HTML kept the same source.  A malformed or unrelated
    payload yields an empty string so the converter falls back to reading the
    MathML text, as it did before.
    """
    payload = _data_mw_payload(math, "math")
    if payload is None:
        return ""
    extsrc = payload.body.get("extsrc")
    return extsrc if isinstance(extsrc, str) else ""


r"""AMS align environments rewritten to the ones Obsidian can render.

``\begin{align}`` and friends are not defined by MathJax's base packages, so
the same layout is expressed with the ``aligned``-family environments instead.
``multline`` is left unchanged because MathJax 4 renders it natively; its
``multlined`` counterpart is not available without mathtools.
"""
_MATH_ENV_ALIASES: Mapping[str, str] = {
    "align": "aligned",
    "align*": "aligned",
    "alignat": "alignedat",
    "alignat*": "alignedat",
    "gather": "gathered",
    "gather*": "gathered",
    "eqnarray": "aligned",
    "eqnarray*": "aligned",
}

r"""Matches the environment name in ``\begin{env}`` and ``\end{env}``."""
_MATH_ENV_RE = re.compile(r"\\(begin|end)\{([^{}]*)\}")


def _strip_math_comments(source: str) -> str:
    r"""Remove TeX ``%`` comments from each line of *source*.

    Parsoid keeps wikitext comments in ``data-mw``, and collapsing the
    newlines first would splice the commented remainder of a line into the
    source that follows.  A ``%`` preceded by an odd number of backslashes is
    escaped, so ``\%`` is a literal percent; ``\\%`` is a line break followed
    by a comment because the pair consumes both backslashes.
    """
    stripped: list[str] = []
    for line in source.split("\n"):
        backslashes = 0
        for position, character in enumerate(line):
            if character == "\\":
                backslashes += 1
            elif character == "%" and backslashes % 2 == 0:
                line = line[:position]
                break
            else:
                backslashes = 0
        stripped.append(line)
    return "\n".join(stripped)


def _normalize_math_source(source: str) -> str:
    """Normalize TeX lifted from HTML into a single-line renderable source.

    Parsoid's ``data-mw`` payload keeps newlines and indentation from the
    wikitext, and Wikipedia math uses environments that Obsidian's MathJax
    build does not define.  Rewriting the environments through
    ``_MATH_ENV_ALIASES`` leaves their optional arguments (for example the
    column count of ``alignat``) in place, and unknown environments pass
    through unchanged so unfamiliar TeX keeps its original meaning.  Comments
    are stripped first, so their text cannot survive the whitespace collapse.
    """

    def _rewrite_environment(match: re.Match[str]) -> str:
        """Rewrite one matched environment name through ``_MATH_ENV_ALIASES``."""
        environment = match.group(2)
        alias = _MATH_ENV_ALIASES.get(environment, environment)
        return f"\\{match.group(1)}{{{alias}}}"

    stripped = _strip_math_comments(source)
    return " ".join(_MATH_ENV_RE.sub(_rewrite_environment, stripped).split())


def _set_math_alttext_from_data_mw(soup: BeautifulSoup | Tag) -> None:
    """Copy Parsoid math source into the ``alttext`` attribute.

    ``WikiHtmlConverter._handle_math`` renders math from ``alttext`` only, so
    a ``<math>`` element carrying its source anywhere else degrades to the
    bare MathML text.  Legacy HTML provides ``alttext`` directly; modern
    Parsoid provides ``data-mw``, and older Parsoid revisions provide an
    ``<annotation encoding="application/x-tex">`` child.  Lifted sources are
    normalized by ``_normalize_math_source``; existing ``alttext`` values are
    never overwritten and never normalized.
    """
    for math in soup.find_all("math"):
        if math.get("alttext"):
            continue
        extsrc = _math_source_from_data_mw(math)
        if not extsrc.strip():
            annotation = math.find(
                "annotation", attrs={"encoding": "application/x-tex"}
            )
            extsrc = annotation.get_text() if isinstance(annotation, Tag) else ""
        normalized = _normalize_math_source(extsrc)
        if normalized:
            math["alttext"] = normalized


def _normalize_math_wrappers(soup: BeautifulSoup | Tag) -> None:
    """Drop MathJax renderings and unwrap invisible math a11y spans.

    A page saved by a browser after MathJax rendered it holds two copies of
    every formula: MathJax's SVG in an ``<mjx-container>`` and the MathML in
    a hidden ``<span class="mwe-math-mathml-a11y">``.  The rendering is a
    duplicate, and the wrapper hides the formula's real siblings, so both
    would mislead the inline-versus-display checks.  Unwrapping restores the
    shape Parsoid HTML already has; an a11y span inside a
    ``mwe-math-element`` wrapper belongs to that shape and stays.

    Wikipedia also emits duplicate LaTeX text after the ``<math>`` element
    inside such spans (the tail ``;\\quad ...}`` of a long equation), and
    the ``alttext`` already carries the whole source, so that text goes.
    """
    for container in soup.find_all("mjx-container"):
        container.decompose()
    for a11y_span in soup.find_all("span", class_="mwe-math-mathml-a11y"):
        if a11y_span.find("math") is None:
            continue
        for a11y_child in list(a11y_span.children):
            if isinstance(a11y_child, NavigableString):
                if a11y_child.strip():
                    a11y_child.extract()
            elif isinstance(a11y_child, Tag) and a11y_child.name not in {
                "math",
                "img",
            }:
                a11y_child.decompose()
        if a11y_span.find_parent(class_="mwe-math-element") is not None:
            continue
        for child in list(a11y_span.children):
            a11y_span.insert_before(child)
        a11y_span.decompose()


def _merge_adjacent_math_dd(dd: Tag) -> None:
    """Merge consecutive inline math spans in a ``<dd>`` element.

    Wikipedia HTML often splits multi-part equations into separate
    ``<span class="mwe-math-element mwe-math-element-inline">``
    children separated only by whitespace. This method detects runs
    of ≥2 such spans (with only whitespace NavigableStrings between)
    and replaces each run with a single merged span whose alttext keeps
    the separator the source had: a control space for whitespace, none
    for adjacent spans.
    """
    # Repeat until no more merges are possible.
    while True:
        children = list(dd.children)
        merged_any = False
        i = 0
        while i < len(children):
            child = children[i]
            if not isinstance(child, Tag) or "mwe-math-element" not in " ".join(
                child.get_attribute_list("class")
            ):
                i += 1
                continue
            # Start of a potential run.
            run = [child]
            gaps = [False]
            pending_gap = False
            j = i + 1
            while j < len(children):
                nxt = children[j]
                if isinstance(nxt, NavigableString):
                    if nxt.strip():
                        break  # non-whitespace text ends run
                    pending_gap = True
                    j += 1
                    continue
                if isinstance(nxt, Tag):
                    # Unwrap transparent spans to find the inner math element.
                    unwrapped = _unwrap_inline_math_span(nxt)
                    if unwrapped is not nxt and unwrapped is not None:
                        nxt = unwrapped
                    if "mwe-math-element" in " ".join(nxt.get_attribute_list("class")):
                        # Break the run if the previous span's alttext does
                        # not end with '=' — a trailing '=' signals the
                        # equation continues into the next span.
                        # Only apply for <p>/<li> to avoid disrupting
                        # existing <dd>/<dt> merges.
                        in_cell = child.find_parent(["td", "th"]) is not None
                        if dd.name in ("p", "li") and run and not in_cell:
                            prev_math = (
                                run[-1]
                                if run[-1].name == "math"
                                else run[-1].find("math")
                            )
                            if isinstance(prev_math, Tag):
                                raw = prev_math.get("alttext", "")
                                if raw:
                                    prev_alt = WikiHtmlConverter._prepare_math_alttext(
                                        str(raw)
                                    ).rstrip()
                                    # Strip trailing braces then check for '='.
                                    if not prev_alt.rstrip("}{{").endswith("="):
                                        break
                        run.append(nxt)
                        gaps.append(pending_gap)
                        pending_gap = False
                        j += 1
                        continue
                break
            if len(run) < 2:
                i = j
                continue
            # Skip if any span in the run is block math — don't merge $$ into $.
            if any(
                "mwe-math-element-block" in " ".join(span.get_attribute_list("class"))
                for span in run
            ):
                i = j
                continue
            # Merge the run into a single span.  The boundary carries the
            # separator the source had: a control space where whitespace
            # stood between the two spans, nothing where they were adjacent.
            merged_alt = ""
            has_part = False
            for index, span in enumerate(run):
                math = span if span.name == "math" else span.find("math")
                if not isinstance(math, Tag):
                    continue
                raw = math.get("alttext", "")
                if not raw:
                    continue
                if has_part:
                    merged_alt += "\\ " if gaps[index] else ""
                merged_alt += WikiHtmlConverter._prepare_math_alttext(str(raw))
                has_part = True
            # Build replacement element.
            new_span = dd.new_tag(
                "span",
                attrs={"class": "mwe-math-element mwe-math-element-inline"},
            )
            new_mathml_span = dd.new_tag(
                "span",
                attrs={"class": "mwe-math-mathml-inline"},
            )
            new_math = dd.new_tag(
                "math",
                attrs={
                    "alttext": merged_alt,
                    "xmlns": "http://www.w3.org/1998/Math/MathML",
                },
            )
            new_annotation = dd.new_tag(
                "annotation",
                attrs={"encoding": "application/x-tex"},
            )
            new_annotation.string = merged_alt
            new_math.append(new_annotation)
            new_mathml_span.append(new_math)
            new_span.append(new_mathml_span)
            # Replace first span; remove rest and surrounding whitespace.
            run[0].replace_with(new_span)
            for span in run[1:]:
                span.extract()
            # Clean up adjacent whitespace NS.
            prev = new_span.previous_sibling
            while isinstance(prev, NavigableString) and not prev.strip():
                to_remove = prev
                prev = to_remove.previous_sibling
                to_remove.extract()
            nxt = new_span.next_sibling
            while isinstance(nxt, NavigableString) and not nxt.strip():
                to_remove = nxt
                nxt = to_remove.next_sibling
                to_remove.extract()
            # Mark the merged span so _is_inline_math knows it was
            # assembled from multiple inline math spans.
            new_span["data-merged-inline"] = ""
            merged_any = True
            break  # restart scan from beginning
        if not merged_any:
            break


def _merge_dl_after_thumb_into_list(soup: BeautifulSoup | Tag) -> None:
    """Merge <dl> paragraphs into preceding list when separated by a thumbnail.

    When a <dl> follows a <div class="thumb"> that follows a <ul>/<ol>,
    the <dd> children belong to the last <li> of that list (they are
    continuations of the list item content).  This restructuring moves
    the <dd> elements into the last <li> and removes the empty <dl>.

    Display-math-only <dl> elements are skipped — they have different
    semantics (equation references, not prose continuations).
    """
    if not isinstance(soup, (BeautifulSoup, Tag)):
        return

    def _content_sibling(ele: Tag, *, following: bool) -> Tag | None:
        """Return the first content sibling, skipping <link>/<style>."""
        if following:
            nxt = ele.find_next_sibling()
            while isinstance(nxt, Tag) and nxt.name in {"link", "style"}:
                nxt = nxt.find_next_sibling()
            return nxt if isinstance(nxt, Tag) else None
        prev = ele.find_previous_sibling()
        while isinstance(prev, Tag) and prev.name in {"link", "style"}:
            prev = prev.find_previous_sibling()
        return prev if isinstance(prev, Tag) else None

    for dl in list(soup.find_all("dl")):
        # Skip display-math-only <dl> — different semantics.
        if _is_display_formula_dl(dl):
            continue

        # Check if previous sibling is a thumbnail.
        prev = _content_sibling(dl, following=False)
        if prev is None or prev.name != "div":
            continue
        if "thumb" not in frozenset(prev.get_attribute_list("class")):
            continue

        # Check if the thumbnail's previous sibling is a list.
        list_ele = _content_sibling(prev, following=False)
        if list_ele is None or list_ele.name not in {"ul", "ol"}:
            continue

        # Get the last <li> of the list.
        li_items = list_ele.find_all("li", recursive=False)
        if not li_items:
            continue
        last_li = li_items[-1]

        # Move <dd> children from <dl> into <p> elements inside the
        # last <li>.  Using <p> instead of <dl> avoids two issues:
        # (1) the <dl> joiner doesn't add a space before the first <dd>,
        # (2) the <dl> suffix always adds a trailing `` <p> ``.
        # Creating a new <dl> preserves the original <dl>'s
        # display-math-only semantics (which trigger the `` <p> \xa0\xa0\xa0\xa0``
        # prefix in the converter).
        dd_children = [c for c in dl.children if isinstance(c, Tag) and c.name == "dd"]
        if not dd_children:
            continue
        for dd in dd_children:
            p = soup.new_tag("p")
            for child in list(dd.children):
                p.append(child.extract())
            last_li.append(p)

        # Remove whitespace NavigableString between the preceding <dl>
        # and our new <p>.  This ensures the preceding <dl> gets the
        # `` <p> `` suffix (with trailing space) instead of `` <p>``
        # (without), which affects the space after the `` <p> `` separator.
        last_appended = list(last_li.children)[-1]
        prev_sibling = last_appended.previous_sibling
        if isinstance(prev_sibling, NavigableString) and not prev_sibling.strip():
            prev_sibling.extract()

        # Remove the empty <dl> from the tree.
        dl.decompose()


def _unwrap_navbox_inline_divs(soup: BeautifulSoup | Tag) -> None:
    """Unwrap inline-only <div> wrappers inside navbox-abovebelow cells.

    A ``<td class="navbox-abovebelow">`` that lacks the ``hlist`` class
    often wraps inline content (an image + a link) in a ``<div>``.  The
    ``<div>`` block-level handler adds a ``\n\n`` suffix which then
    becomes ``<br/> <br/>`` in table-cell postprocessing — an unwanted
    separator between the icon and the link text.

    This function unwraps such ``<div>`` elements (replacing them with
    their children) so the content stays on one line.
    """
    for td in soup.find_all("td", class_=lambda c: c and "navbox-abovebelow" in c):
        classes = frozenset(td.get_attribute_list("class"))
        if "hlist" in classes:
            continue
        for div in td.find_all("div", recursive=False):
            # Only unwrap if every child is inline/transparent (no block tags).
            if any(
                isinstance(child, Tag) and child.name in _BLOCK_TAGS
                for child in div.children
            ):
                continue
            div.unwrap()


def _normalized_text(ele: PageElement) -> str:
    """Return *ele*'s text with whitespace runs collapsed."""
    return " ".join(ele.get_text(" ", strip=True).split())


def _is_title_box_table(table: Tag) -> bool:
    """Return True if *table* is a header-less box titled by its first row.

    Wikipedia renders ``{{math proof}}`` and related theorem boxes as a
    ``wikitable`` with one cell per row, no header cell, and a bold title
    alone in the first row.  Such a table has no header row to become a
    Markdown table header, and it emits no separator row, so its rows
    would reach the output as literal pipe paragraphs.
    """
    if "wikitable" not in frozenset(table.get_attribute_list("class")):
        return False
    if table.find("th") is not None or table.find("caption") is not None:
        return False
    if table.find_parent("table") is not None:
        return False
    rows = table.find_all("tr")
    if len(rows) < 2:
        return False
    cells = [row.find_all(["td", "th"], recursive=False) for row in rows]
    if any(len(row_cells) != 1 for row_cells in cells):
        return False
    title_cell = cells[0][0]
    bold = title_cell.find_all(["b", "strong"])
    if len(bold) != 1:
        return False
    return _normalized_text(title_cell) == _normalized_text(bold[0])


def _block_math_wrapper(latex: str, factory: BeautifulSoup) -> Tag:
    """Build a block ``mwe-math-element`` wrapper for promoted formulas."""
    outer = factory.new_tag(
        "span",
        attrs={"class": "mwe-math-element mwe-math-element-block"},
    )
    inner = factory.new_tag(
        "span",
        attrs={"class": "mwe-math-mathml-display mwe-math-mathml-a11y"},
    )
    math = factory.new_tag("math", attrs={"display": "block", "alttext": latex})
    semantics = factory.new_tag("semantics")
    semantics.append(factory.new_tag("mrow"))
    math.append(semantics)
    img = factory.new_tag(
        "img",
        attrs={
            "alt": latex,
            "aria-hidden": "true",
            "class": "mwe-math-fallback-image-display mw-invert skin-invert",
        },
    )
    inner.append(math)
    inner.append(img)
    outer.append(inner)
    return outer


def _promote_display_formula_texhtml_dls(soup: BeautifulSoup | Tag) -> None:
    """Promote sole texhtml formulas in display-formula ``<dl>`` rows to block math.

    Converts qualifying ``span.texhtml`` formula elements to block
    ``mwe-math-element`` wrappers so existing display-math normalization,
    punctuation absorption, and rendering logic apply.
    """
    factory: BeautifulSoup | None = None
    if isinstance(soup, BeautifulSoup):
        factory = soup
    else:
        for element in (soup, *soup.parents):
            if isinstance(element, BeautifulSoup):
                factory = element
                break
    if factory is None:
        factory = BeautifulSoup("", "html.parser")
    for dl in soup.find_all("dl"):
        if not isinstance(dl, Tag) or not _is_display_formula_dl(dl):
            continue
        for row in _significant_children(dl):
            if not isinstance(row, Tag) or row.name != "dd":
                continue
            formula = _dd_display_formula_element(row)
            if formula is None or not _is_texhtml_formula_element(formula):
                continue
            latex = LatexConverter.texhtml_to_latex(formula)
            if not latex:
                continue
            formula.replace_with(_block_math_wrapper(latex, factory))


def _append_box_cell_content(quote: Tag, cell: Tag, soup: BeautifulSoup | Tag) -> None:
    """Append *cell*'s content to *quote*, wrapping inline runs in <p> tags."""
    pending: list[PageElement] = []

    def flush() -> None:
        """Wrap the pending inline run in a paragraph and start a new run."""
        if not pending:
            return
        paragraph = soup.new_tag("p")
        for node in pending:
            paragraph.append(node.extract())
        quote.append(paragraph)
        pending.clear()

    for child in list(cell.children):
        if (
            isinstance(child, Tag)
            and child.name in table_equation._EQUATION_BOX_BODY_BLOCK_TAGS
        ):
            flush()
            quote.append(child.extract())
        else:
            pending.append(child)
    flush()


def _rewrite_title_box_tables(soup: BeautifulSoup | Tag) -> None:
    """Render title-box tables (e.g. ``{{math proof}}``) as blockquotes.

    Without a header row a title box cannot become a Markdown table, and its
    pipe rows used to reach the output as literal paragraphs.  The paragraph
    parse also dropped the display-math tokens inside them, so the spacing
    pass skipped every ``$$…$$`` span in the box body.

    Moving the content into ``<blockquote class="math_proof">`` reuses the
    box renderer: the title gets its own ``> `` line, a blank ``> `` line
    separates it from the body, and the body parses as ordinary paragraphs.
    """
    for table in list(soup.find_all("table")):
        if not _is_title_box_table(table):
            continue
        rows = table.find_all("tr")
        cells = [row.find_all(["td", "th"], recursive=False) for row in rows]
        quote = soup.new_tag("blockquote")
        quote["class"] = "math_proof"
        quote.append(cells[0][0].find_all(["b", "strong"])[0].extract())
        for row_cells in cells[1:]:
            _append_box_cell_content(quote, row_cells[0], soup)
        table.replace_with(quote)


def _merge_adjacent_numblk_tables(ele: PageElement) -> None:
    """Merge chains of adjacent <table class="numblk"> siblings into one table.

    Adjacent numblk tables share the same parent and have only whitespace
    or non-content siblings (``<link>``, ``<style>``) between them.  This
    function moves ``<tr>`` elements from each subsequent numblk table
    into the first table's ``<tbody>``, then decomposes the subsequent
    table.  The inner while-loop handles chains of 3+ tables.
    """
    if not isinstance(ele, Tag):
        return
    for table in list(ele.find_all("table", class_="numblk")):
        while True:
            nxt = table.find_next_sibling()
            while isinstance(nxt, Tag) and nxt.name in {"link", "style"}:
                nxt = nxt.find_next_sibling()
            if not isinstance(nxt, Tag) or nxt.name != "table":
                break
            if "numblk" not in frozenset(nxt.get_attribute_list("class")):
                break
            # Both are numblk tables and adjacent — merge rows.
            # Tag each row with its originating table id so anchors
            # can be placed inside the correct equation-number cell.
            src_id = nxt.get("id")
            for tr in (nxt.find("tbody") or nxt).find_all("tr"):
                if src_id and not tr.get("data-origin-id"):
                    tr["data-origin-id"] = src_id
            dst_id = table.get("id")
            if dst_id:
                for tr in (table.find("tbody") or table).find_all("tr"):
                    if not tr.get("data-origin-id"):
                        tr["data-origin-id"] = dst_id
            src_tbody = nxt.find("tbody") or nxt
            dst_tbody = table.find("tbody") or table
            for tr in src_tbody.find_all("tr"):
                dst_tbody.append(tr.extract())
            nxt.decompose()


def _drop_style_elements(soup: BeautifulSoup | Tag) -> None:
    """Strip every ``<style>`` element: CSS is never content."""
    for style_tag in soup.find_all("style"):
        style_tag.decompose()


def _drop_cs1_maintenance_spans(soup: BeautifulSoup | Tag) -> None:
    """Drop the CS1-maintenance citation-comment spans."""
    for cs1_maint in soup.find_all("span", class_="cs1-maint"):
        cs1_maint.decompose()


def _merge_adjacent_math_rows(soup: BeautifulSoup | Tag) -> None:
    """Merge consecutive inline math spans in text rows.

    The rows are ``<dd>``, ``<dt>``, ``<p>``, and ``<li>``.
    """
    for row in soup.find_all(["dd", "dt", "p", "li"]):
        _merge_adjacent_math_dd(row)


def _absorb_external_math_punctuation(soup: BeautifulSoup | Tag) -> None:
    """Absorb trailing punctuation from sibling text into math alttext."""
    for container in soup.find_all(list(_DISPLAY_MATH_CONTAINERS | {"p", "dd"})):
        WikiHtmlConverter._normalize_external_math_punctuation(container)


def _replace_texhtml_spans_with_math(soup: BeautifulSoup | Tag) -> None:
    """Replace ``texhtml`` spans that plain text cannot carry.

    The whole span becomes one ``<math>`` element, script included, so this
    has to run before the ``sfrac`` pass: a fraction replaced first would
    split the span instead of converting it as a unit.
    """
    LatexConverter.replace_texhtml_math_with_math(soup, soup)  # ty: ignore[invalid-argument-type] — Tag.new_tag works identically


def _replace_sfrac_spans_with_math(soup: BeautifulSoup | Tag) -> None:
    """Replace ``sfrac`` spans outside any ``texhtml`` span with ``<math>``."""
    for span in soup.find_all("span"):
        LatexConverter.replace_sfrac_with_math(span, soup)  # ty: ignore[invalid-argument-type] — Tag.new_tag works identically


def _drop_media_player_durations(soup: BeautifulSoup | Tag) -> None:
    """Drop the media player's own duration label and timestamp.

    MediaWiki renders ``Duration: 14 seconds.`` plus the ``0:14`` stamp inside
    its player as interface text, not content, and it would otherwise open a
    figure with a bold timestamp.  The player container itself stays, since
    the media embed and the filename collection read it.
    """
    for duration in soup.find_all("span", class_="mw-tmh-duration"):
        duration.decompose()


def _clean_annotated_image_divs(soup: BeautifulSoup | Tag) -> None:
    """Remove annotation divs and ``noviewer`` spans from annotated images."""
    for div in soup.find_all("div", typeof=lambda v: v and "mw:Transclusion" in str(v)):
        if "annotated image" in str(div.get("data-mw", "")):
            for ann_div in div.find_all(
                "div", id=lambda v: v and v.startswith("annotation_")
            ):
                ann_div.decompose()
            for noviewer in div.find_all("span", class_="noviewer"):
                noviewer.decompose()


def _merge_templatequote_citations(soup: BeautifulSoup | Tag) -> None:
    """Move a ``templatequotecite`` attribution into the preceding quote.

    The quote and its source then render as one Markdown blockquote block.
    """
    for quote in soup.find_all("blockquote", class_="templatequote"):
        cite = quote.find_next_sibling()
        if isinstance(cite, Tag) and "templatequotecite" in cite.get_attribute_list(
            "class"
        ):
            quote.append(cite.extract())


"""The HTML tree mutations run before conversion, in the order they run.

This tuple is the single statement of which preprocess passes exist and what
order they take; ``_preprocess_html`` only walks it.
"""
_PREPROCESS_STEPS: tuple[tuple[str, Callable[[BeautifulSoup | Tag], None]], ...] = (
    ("drop style elements", _drop_style_elements),
    ("drop cs1 maintenance spans", _drop_cs1_maintenance_spans),
    ("merge adjacent numblk tables", _merge_adjacent_numblk_tables),
    (
        "normalize math wrappers; decompose mjx-container and unwrap a11y spans",
        _normalize_math_wrappers,
    ),
    (
        "lift math source from data-mw and annotation fallback",
        _set_math_alttext_from_data_mw,
    ),
    ("merge adjacent inline math spans", _merge_adjacent_math_rows),
    ("promote display-formula texhtml dls", _promote_display_formula_texhtml_dls),
    ("absorb external math punctuation", _absorb_external_math_punctuation),
    ("replace texhtml spans with math", _replace_texhtml_spans_with_math),
    ("replace sfrac spans with math", _replace_sfrac_spans_with_math),
    ("drop media player duration labels", _drop_media_player_durations),
    ("clean annotated image divs", _clean_annotated_image_divs),
    ("merge dls after thumbnails into lists", _merge_dl_after_thumb_into_list),
    ("unwrap navbox inline divs", _unwrap_navbox_inline_divs),
    ("merge templatequote citations", _merge_templatequote_citations),
    ("rewrite title box tables", _rewrite_title_box_tables),
)


def _preprocess_html(soup: BeautifulSoup | Tag) -> None:
    """Run each preprocess pass over the HTML tree in ``_PREPROCESS_STEPS`` order.

    A document-level tree rewrite belongs in the tuple, so it can be inserted
    or reordered without editing this function.  The converter's handlers also
    rewrite a few nodes in place while rendering (see ``converter``'s module
    docstring); that is not where document-level cleanup goes.
    """
    if not isinstance(soup, (BeautifulSoup, Tag)):
        return
    for _name, step in _PREPROCESS_STEPS:
        step(soup)


async def wiki_html_to_plaintext(
    ele: PageElement,
    *,
    out_to_archive: MutableSet[str],
    list_stack: tuple[int, ...] = (),
    escape: bool = True,
    refs: bool,
    redirect_map: Mapping[str, _RedirectInfo],
    converter: WikiHtmlConverter | None = None,
    image_metadata: Mapping[str, str] | None = None,
) -> str:
    """Convert a Wikipedia HTML element tree to a Markdown string.

    Preprocessing and conversion mutate the working tree.  To keep this
    function side-effect free for callers, the input is deep-copied before
    any preprocessing when it is a parsed ``BeautifulSoup``/``Tag`` tree.
    The returned Markdown is the only observable output.

    Parameters
    ----------
    converter:
        Optional pre-configured converter instance (e.g. with custom
        paths for testing). Creates a default one if not provided.
    image_metadata:
        Pre-fetched image description metadata (``File:XXX`` → description).
    """
    working = copy.deepcopy(ele) if isinstance(ele, (BeautifulSoup, Tag)) else ele
    # Preprocess: mutate the working HTML tree before conversion.
    if isinstance(working, (BeautifulSoup, Tag)):
        _preprocess_html(working)
    if converter is None:
        soup = working if isinstance(working, BeautifulSoup) else None
        converter = WikiHtmlConverter(image_metadata=image_metadata, soup=soup)
    result = converter.convert(
        working,
        out_to_archive=out_to_archive,
        list_stack=list_stack,
        escape=escape,
        refs=refs,
        redirect_map=redirect_map,
    )
    # Create redirect symlinks collected during conversion.  The drain takes
    # the actions off the converter, so a document converted next on the same
    # instance cannot replay them.
    for from_name, to_name in converter._drain_pending_redirects():
        await _create_redirect_symlinks(
            converter._converted_wiki_dir,
            converter._converted_wiki_lang_dir,
            from_name,
            to_name,
        )
    # Replace non-breaking spaces with regular spaces (residues from
    # citation spans, HTML &nbsp; in list items, etc.). Replace \n\xa0
    # (newline followed by non-breaking space) first to remove leading
    # non-breaking spaces on empty-looking lines, then replace remaining
    # \xa0 with regular spaces.
    result = (
        result.replace("\n\xa0", "\n\n")
        .replace("\xa0", " ")
        .replace("\u200a", "&hairsp;")
    )
    # Strip trailing whitespace from each line.
    result = "\n".join(line.rstrip(" \t") for line in result.split("\n"))
    # Deduplicate doubled <p> separators from overlapping suffix/prefix.  A
    # measured shape is two <dl> siblings inside one <li>: the first ends with
    # `` <p> `` and the next starts with `` <p> ``, so the two meet.  A <dl>
    # after ``</ul>`` was probed too and produced no doubled separator, so
    # that pairing is unproven here.  Image alt text joined with `` <p> ``
    # (``WikiHtmlConverter._derive_media_alt``) is exercised by the
    # ``hydrogen atom`` fixture: its recorded image description carries
    # ``\n\n\n\n`` runs, ``alt.split("\n\n")`` yields empty paragraphs, and
    # the join emits `` <p>  <p> ``.  An enclosing block's whitespace collapse
    # can narrow that gap to one space before this point; ``\s*`` absorbs
    # either.
    #
    # The collapse is idempotent: a run of three separators such as
    # `` <p> <p> <p> `` collapses to `` <p> `` after two passes.  One pass
    # would leave a pair, so the substitution repeats until no further
    # change occurs.
    #
    # The order against the math separation below is defensive: a pair split
    # across a newline would leave `` <p>`` at the start of a line, where it
    # opens a mistune HTML block that ends at the next blank line and hides
    # the math on that line from the spacing pass (a line without math passes
    # through unchanged).  No probed construct splits the pair across a line,
    # and either order produced identical output on every probed input, so
    # the hazard is not live on what has been measured.
    previous = None
    while previous != result:
        previous = result
        result = re.sub(r"(<p>?)\s*<p>", r"\1", result)
    # Separate math delimiters from adjacent text.  Run before table
    # reformatting so inserted spaces count toward column widths; running
    # it after would grow cells past their padding and misalign pipes
    # (MD060).
    result = md_postprocess._separate_block_math(result)
    # Pad table columns to the widest content per column.
    result = table_markdown._reformat_table(result)
    # Insert MD028 suppression comments between adjacent blockquote blocks.
    result = md_postprocess._separate_block_quotes(result)
    # Collapse excessive blank lines.
    result = re.sub(r"\n{3,}", r"\n\n", result)
    result = result.strip()
    return result + "\n" if result else result


async def run_pipeline(
    html: BeautifulSoup,
    *,
    session: ClientType | None = None,
    redirect_map: MutableMapping[str, _RedirectInfo] | None = None,
    image_metadata: Mapping[str, str] | None = None,
    cache_path: PurePath | None = None,
    names_map: Mapping[str, str] | None = None,
    wiki_dir: PathLike[str] | None = None,
    wiki_lang_dir: PathLike[str] | None = None,
    refs: bool = True,
    page_name: str | None = None,
) -> tuple[str, set[str]]:
    """Run the full conversion pipeline on parsed Wikipedia HTML.

    Every external-data dependency can be overridden, making it possible
    to test the full pipeline without HTTP requests or filesystem access.

    Parameters
    ----------
    html:
        Parsed HTML tree to convert.
    session:
        ``aiohttp.ClientSession`` to use for API calls. If not provided and
        needed (when *redirect_map* or *image_metadata* is ``None``), one is
        created automatically.
    redirect_map:
        Pre-resolved redirect map. If provided, skips all redirect
        resolution and session creation.
    image_metadata:
        Pre-resolved image description metadata (``File:XXX`` → description).
        If provided, skips the image-metadata API calls.
    cache_path:
        Alternative path for the redirect cache file.
        Defaults to ``_REDIRECT_CACHE_PATH``.
    names_map:
        Alternative filename rename map. Passed to ``WikiHtmlConverter``.
        ``None`` uses the module-level ``_NAMES_MAP``. An empty mapping means
        "no map" (no renames), not "use default". Removals are not representable;
        the conversion flow never deletes name-map entries.
    wiki_dir:
        Alternative wiki root directory.
        Defaults to ``_CONVERTED_WIKI_DIRECTORY``.
    wiki_lang_dir:
        Alternative language subdirectory.
        Defaults to ``_CONVERTED_WIKI_LANGUAGE_DIRECTORY``.
    refs:
        Whether to include reference citations in the output.

    Returns
    -------
    tuple[str, set[str]]
        ``(output_text, set_of_filenames_to_archive)``.
    """
    out_to_archive = set[str]()

    # If all data is already provided, skip session/API entirely.
    if redirect_map is not None and image_metadata is not None:
        output = await wiki_html_to_plaintext(
            html,
            out_to_archive=out_to_archive,
            redirect_map=redirect_map,
            refs=refs,
            converter=_make_converter(
                wiki_dir,
                wiki_lang_dir,
                image_metadata,
                names_map,
                soup=html,
                page_name=page_name,
            ),
        )
        return output, out_to_archive

    # Create a session if needed for API calls.
    if session is None:
        # soup is deliberately not forwarded: converting with soup=html vs
        # soup=None produced identical bytes on six fixtures (soup uses are
        # tag factories only).
        return await _create_session_and_run(
            html,
            redirect_map=redirect_map,
            image_metadata=image_metadata,
            cache_path=cache_path,
            names_map=names_map,
            wiki_dir=wiki_dir,
            wiki_lang_dir=wiki_lang_dir,
            refs=refs,
            page_name=page_name,
        )

    # Resolve redirects if needed.
    if redirect_map is None:
        resolved_cache_path: PurePath = (
            cache_path if cache_path is not None else _cfg._REDIRECT_CACHE_PATH
        )
        titles = _collect_link_titles(html)
        cache = _load_redirect_cache(cache_path=resolved_cache_path)
        redirect_map = await _resolve_redirects(
            session, titles, cache, cache_path=resolved_cache_path
        )

    # Resolve image metadata if needed.
    if image_metadata is None:
        image_filenames = _collect_image_filenames(html)
        image_metadata = await _resolve_image_metadata(
            session, image_filenames, names_map=names_map
        )

    # Convert.
    output = await wiki_html_to_plaintext(
        html,
        out_to_archive=out_to_archive,
        redirect_map=redirect_map,
        refs=refs,
        converter=_make_converter(
            wiki_dir, wiki_lang_dir, image_metadata, names_map, page_name=page_name
        ),
    )
    return output, out_to_archive


def _make_converter(
    wiki_dir: PathLike[str] | None = None,
    wiki_lang_dir: PathLike[str] | None = None,
    image_metadata: Mapping[str, str] | None = None,
    names_map: Mapping[str, str] | None = None,
    soup: BeautifulSoup | None = None,
    page_name: str | None = None,
) -> WikiHtmlConverter:
    """Create a WikiHtmlConverter with default path fallbacks."""
    return WikiHtmlConverter(
        converted_wiki_dir=wiki_dir or _cfg._CONVERTED_WIKI_DIRECTORY,
        converted_wiki_lang_dir=wiki_lang_dir
        or _cfg._CONVERTED_WIKI_LANGUAGE_DIRECTORY,
        image_metadata=image_metadata or {},
        names_map=names_map,
        soup=soup,
        page_name=page_name,
    )


@asynccontextmanager
async def _make_session() -> AsyncIterator[RetryClient]:
    """Yield a retrying session for the Wikimedia APIs.

    Every caller reaches the APIs through the same connector, headers, and
    retry policy, so the configuration has one definition.
    """
    async with ClientSession(
        connector=TCPConnector(limit_per_host=_cfg._MAX_CONCURRENT_REQUESTS_PER_HOST),
        headers={
            "Accept-Encoding": "gzip",
            "User-Agent": _cfg.USER_AGENT,
        },
        trust_env=True,
    ) as raw_session:
        session = RetryClient(
            client_session=raw_session,
            retry_options=_cfg._WikimediaRetry(
                attempts=3,
                start_timeout=1.0,
                max_timeout=30.0,
                statuses={429},
            ),
            raise_for_status=False,
        )
        try:
            yield session
        finally:
            await session.close()


async def _create_session_and_run(
    html: BeautifulSoup,
    *,
    redirect_map: MutableMapping[str, _RedirectInfo] | None = None,
    image_metadata: Mapping[str, str] | None = None,
    cache_path: PurePath | None = None,
    names_map: Mapping[str, str] | None = None,
    wiki_dir: PathLike[str] | None = None,
    wiki_lang_dir: PathLike[str] | None = None,
    refs: bool = True,
    page_name: str | None = None,
) -> tuple[str, set[str]]:
    """Create a ClientSession and run the full pipeline."""
    async with _make_session() as session:
        return await run_pipeline(
            html,
            session=session,
            redirect_map=redirect_map,
            image_metadata=image_metadata,
            cache_path=cache_path,
            names_map=names_map,
            wiki_dir=wiki_dir,
            wiki_lang_dir=wiki_lang_dir,
            refs=refs,
            page_name=page_name,
        )
