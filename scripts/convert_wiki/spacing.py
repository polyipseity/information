"""Rendered-adjacency predicates: what abuts a node in the Markdown output.

The converter walks the tree, but its whitespace decisions are about the
*rendered* neighbours: ``_handle_span`` flattens a transparent ``<span>``, an
empty wrapper renders nothing, and an emphasis run contributes markers of its
own.  These predicates answer those questions from the tree alone, so the
converter can ask them without carrying the answers on the instance.  The
transparency model and the emphasis-routing decision share one vocabulary
(``_renders_emphasis``), which is why the bold/italic constants live here
beside it rather than inside the dispatch class.  Two structural constants
live here as well: ``_HEADER_REGEX``, which the dispatch table and the
heading logic both read to recognize a heading tag, and
``_NEWLINE_TO_SPACE_MAP``, the structural-whitespace translation
``_convert_text_node`` applies before collapsing spaces.
"""

import re
import unicodedata
from string import punctuation

from bs4 import NavigableString, PageElement, Tag
from bs4.element import PreformattedString

from . import config as _cfg
from .template_config import (
    _ATOMIC_TAGS,
    _BLOCK_TAGS,
    _MEDIA_TAGS,
    _OPAQUE_SPAN_CLASSES,
)

"""Exported names from this module."""
__all__ = ()

"""Regex for matching header tags (``h1``, ``h2``, etc.)."""
_HEADER_REGEX = re.compile(r"^h(\d)$")
"""Tags that render as bold or italic."""
_BOLD_OR_ITALIC = frozenset({"b", "em", "i", "strong"})
"""Bold font-weight style detector."""
_BOLD_FONT_STYLE_REGEX = re.compile(r"\bfont-weight\s*:\s*bold\b", re.IGNORECASE)
"""Italic font-style detector."""
_ITALIC_FONT_STYLE_REGEX = re.compile(r"\bfont-style\s*:\s*italic\b", re.IGNORECASE)
"""Classes that render italic from a stylesheet instead of an inline style."""
_ITALIC_CLASSES = frozenset({"mvar"})
"""Structural whitespace translated to a plain space before stripping."""
_NEWLINE_TO_SPACE_MAP = str.maketrans({c: " " for c in "\t\n\r\x0b\x0c"})


"""
Classes whose entire subtree ``convert`` discards before dispatch.

``convert`` returns an empty string for these, so nothing inside them reaches
the output and no element in the subtree can be a rendered neighbour.
"""
_DISCARDED_CLASSES = frozenset({"mw-cite-backlink", "mw-editsection"})


def _discards_subtree(classes: frozenset[str], *, refs: bool) -> bool:
    """Whether ``convert`` drops an element carrying *classes* entirely.

    ``<sup class="reference">`` renders a citation link only when references
    are rendered at all, so the verdict depends on ``refs`` as well as on the
    classes.
    """
    return bool(_DISCARDED_CLASSES & classes) or ("reference" in classes and not refs)


def _needs_marker(character: str) -> bool:
    """Whether *character* needs a markdown separator marker beside it.

    Whitespace separates, and so does punctuation -- but only punctuation.
    ``/`` and ``_`` are the exception: both are punctuation, yet they join
    words rather than split them, so a marker is still required.  Every
    other character counts as word material, which is what keeps an
    intraword marker from closing the emphasis early.

    ASCII punctuation separates unconditionally.  CommonMark counts the
    ASCII symbols (``$``, ``+``, ``<``, ``=``, ``>``, ``^``, ``|``, ``~``)
    as punctuation too, and no renderer disagrees, so there is nothing to
    decide.

    Beyond ASCII the split is by Unicode general category, and here the
    spec itself moved: CommonMark 0.27 called a punctuation character one
    in the ``P`` categories alone, while 0.28 widened it to ``P`` plus
    ``S``.  A renderer built on the older rule reads a symbol as word
    material, so ``∂_L_`` renders as a literal underscore instead of an
    emphasis.  Emitting the separator is right under either rule -- an
    extra one is an invisible HTML comment, a missing one loses the
    emphasis -- so ``P`` separates and ``S`` does not: ``∂`` (U+2202
    PARTIAL DIFFERENTIAL) and ``⁄`` (U+2044 FRACTION SLASH) carry a
    marker, while ``′`` (U+2032 PRIME) and ``’`` (U+2019 RIGHT SINGLE
    QUOTE) need none.

    ``_TIGHT_MATH_SIGN_CHARACTERS`` in :mod:`config` covers the one sign
    this predicate cannot see: the ASCII ``+``, which is punctuation and so
    looks like a separator until you notice how tightly it binds.
    """
    if character in "/_":
        return True
    if character.isspace():
        return False
    if ord(character) < 128:
        return character not in punctuation
    return unicodedata.category(character)[0] != "P"


def _binds_tightly(character: str) -> bool:
    """Whether *character* is a math sign that binds tightly to adjacent emphasis."""
    return character in _cfg._TIGHT_MATH_SIGN_CHARACTERS


def _needs_separator_before(sibling: PageElement | None) -> bool:
    """Whether a separator is needed before the block."""
    if isinstance(sibling, Tag):
        # Descend through spans to the last child that renders: a span's
        # emphasis markers wrap its content without changing what abuts the
        # element after it, so the child's own trailing text decides.
        last: PageElement = sibling
        while isinstance(last, Tag) and last.name == "span" and last.contents:
            last = last.contents[-1]
        if isinstance(last, Tag):
            return _renders_emphasis(last)
        sibling = last
    if not isinstance(sibling, NavigableString):
        return False
    text = str(sibling)
    if not text or _needs_marker(text[-1]):
        return True
    # A math sign binds tightly to what follows it (``−t``, ``±c``),
    # so an emphasis marker abutting it needs a separator of its own.
    return _binds_tightly(text[-1])


def _needs_separator_after(sibling: PageElement | None) -> bool:
    """Whether a separator is needed after the block.

    Mirrors ``_needs_separator_before``: walk to the first node that
    renders at the block's trailing edge and ask the same question of its
    leading character.  Transparent spans are walked past because their
    own markers wrap their content rather than abut the block, and a span
    holding only whitespace stops the walk, since that space is what
    separates.  A non-text edge renders an edge of its own — an emphasis
    run opens with its marker — so it needs no marker of ours.
    """
    if sibling is None:
        return False
    first: PageElement | None = sibling
    while isinstance(first, Tag) and _is_transparent_span(first):
        # Whitespace counts as content here: skipping it would walk past
        # the gap span's own space to the text behind it.
        child = next(
            (
                candidate
                for candidate in first.contents
                if not isinstance(candidate, PreformattedString)
                and str(candidate) != ""
                and (
                    isinstance(candidate, NavigableString)
                    or not _renders_nothing(candidate, refs=False)
                )
            ),
            None,
        )
        if child is None:
            return False
        first = child
    if not isinstance(first, NavigableString):
        return False
    text = str(first)
    if not text:
        return False
    return _needs_marker(text[0]) or _binds_tightly(text[0])


def _rendered_edge_node(
    ele: PageElement | None, *, following: bool, refs: bool
) -> PageElement | None:
    """Return the node holding the character at *ele*'s rendered edge.

    The answer comes from the *rendered* edge, so the walk steps through
    inline wrappers (``<bdi>``, ``<math>``, nested spans) and past markup
    that renders nothing rather than stopping at the first element boundary.

    ``None`` means the edge is a boundary rather than a character: a block
    element, ``<br>``, markup that never renders, or the document edge.
    Those separate blocks instead of joining words.
    """
    node: PageElement | None = ele
    while node is not None:
        if isinstance(node, PreformattedString):
            return None
        if isinstance(node, NavigableString):
            return node
        if not isinstance(node, Tag):
            return None
        if node.name == "img":
            # An image has no children yet still renders an inline token.
            return node
        if node.name in _BLOCK_TAGS:
            return None
        children = tuple(node.contents)
        if not following:
            children = children[::-1]
        node = next(
            (child for child in children if not _renders_nothing(child, refs=refs)),
            None,
        )
    return None


def _nearest_edge_is_word(
    ele: PageElement | None, *, following: bool, refs: bool
) -> bool:
    """Whether the nearest rendered character at *ele*'s edge is a word character.

    The whitespace branch asks this of both neighbours.  A run of whitespace
    is the only separation between two words, so it must survive whitespace
    collapsing whenever both rendered edges are word characters; the previous
    neighbour is judged by its last character and the next by its first.

    When the walk reaches a transparent span, it descends through the span
    to find the first rendered content beyond it.  A transparent span with
    only whitespace is treated as a non-word gap (returns ``False``),
    preserving the space that separates a word from the span.

    Block-level tags (``_BLOCK_TAGS``) and ``<br>`` stop the walk: a
    whitespace run touching one of them separates block elements, so it
    carries no inline separation.
    """
    node: PageElement | None = ele
    while node is not None:
        if isinstance(node, PreformattedString):
            return False
        if isinstance(node, NavigableString):
            text = str(node)
            if not text.strip():
                return False
            return not (text[0] if following else text[-1]).isspace()
        if not isinstance(node, Tag):
            return False
        if node.name == "img":
            # An image renders an inline token even though it has no children.
            return True
        if node.name in _BLOCK_TAGS:
            return False
        # A transparent span with only whitespace is a gap, not a word.
        # Walk past it to find the next rendered element beyond the gap.
        if (
            node.name == "span"
            and _is_transparent_span(node)
            and all(_inert_gap_content(c, refs=refs) for c in node.contents)
        ):
            # Continue walking to the span's next sibling (or parent's sibling)
            # to find what lies beyond this gap.
            node = node.next_sibling if following else node.previous_sibling
            continue
        children = tuple(node.contents)
        if not following:
            children = children[::-1]
        node = next(
            (child for child in children if not _renders_nothing(child, refs=refs)),
            None,
        )
    return False


def _inert_gap_content(child: PageElement, *, refs: bool) -> bool:
    """Whether *child* contributes no word character to a span's edge.

    Whitespace-only text (any Unicode space, including hair spaces) and
    markup that renders nothing are both gaps: the walk steps past them
    to the nearest word character beyond.
    """
    if isinstance(child, PreformattedString):
        return _renders_nothing(child, refs=refs)
    if isinstance(child, NavigableString):
        return not str(child).strip()
    return _renders_nothing(child, refs=refs)


def _meets_block_boundary(ele: PageElement, *, following: bool, refs: bool) -> bool:
    """Whether *ele*'s text edge meets a block boundary rather than a character.

    True at the document edge and where a block element or ``<br>`` renders;
    false whenever some character is rendered there, even a space.  Callers
    use it to tell "nothing is rendered beside this run" from "the run's
    neighbour is itself whitespace".
    """
    neighbour = _rendered_neighbour(ele, following=following, refs=refs)
    return _rendered_edge_node(neighbour, following=following, refs=refs) is None


def _whitespace_run_renders(ele: PageElement, *, following: bool, refs: bool) -> bool:
    """Whether a whitespace-only text node separates two merged tokens.

    Asked of both directions before a whitespace-only node is kept, because
    its neighbour may already supply the same separation.
    """
    if _in_texhtml(ele):
        return False
    neighbour = _rendered_neighbour(ele, following=following, refs=refs)
    return _nearest_edge_is_word(neighbour, following=following, refs=refs)


def _renders_emphasis(ele: Tag) -> bool:
    """Whether *ele* is routed to ``_handle_bold_italic``.

    Covers the explicit emphasis tags and any element whose inline style
    forces bold or italic.  ``_dispatch`` and ``_is_transparent_span`` both
    use this, so the routing decision and the transparency model cannot
    drift apart.
    """
    return bool(
        ele.name in _BOLD_OR_ITALIC
        or _BOLD_FONT_STYLE_REGEX.search(str(ele.get("style", "")))
        or _ITALIC_FONT_STYLE_REGEX.search(str(ele.get("style", "")))
        or _ITALIC_CLASSES.intersection(ele.get_attribute_list("class"))
    )


def _renders_bold(ele: Tag) -> bool:
    """Whether *ele* renders bold emphasis (tag or CSS font-weight: bold)."""
    return bool(
        ele.name in {"b", "strong"}
        or _BOLD_FONT_STYLE_REGEX.search(str(ele.get("style", "")))
    )


def _renders_italic(ele: Tag) -> bool:
    """Whether *ele* renders italic emphasis (tag, CSS font-style, or mvar class)."""
    return bool(
        ele.name in {"em", "i"}
        or _ITALIC_FONT_STYLE_REGEX.search(str(ele.get("style", "")))
        or _ITALIC_CLASSES.intersection(ele.get_attribute_list("class"))
    )


def _is_transparent_span(ele: PageElement | None) -> bool:
    """Whether *ele* is a ``<span>`` that renders nothing of its own.

    Such a span is flattened by ``_handle_span``: its children take its
    place in the rendered output, so the wrapper's own siblings become
    their rendered neighbours.  A span is opaque when ``_dispatch`` routes
    it to an emphasis handler (which emits ``__``/``_`` markers), or when
    ``convert`` gives it a class-driven prefix, suffix, or block spacing.
    """
    if not isinstance(ele, Tag) or ele.name != "span":
        return False
    classes = frozenset(ele.get_attribute_list("class"))
    if "hatnote" not in classes and _renders_emphasis(ele):
        return False
    return not classes & _OPAQUE_SPAN_CLASSES


def _renders_nothing(ele: PageElement, *, refs: bool) -> bool:
    """Whether *ele* contributes no text, image, or separating space.

    An empty ``<span>`` renders nothing, and neither does an emphasis span
    whose whole body is whitespace: ``convert`` drops the collapsed result,
    so the markers around it never appear.  A subtree ``convert`` discards
    outright renders nothing either, whatever text it holds.
    """
    if isinstance(ele, Tag) and _discards_subtree(
        frozenset(ele.get_attribute_list("class")), refs=refs
    ):
        return True
    if isinstance(ele, PreformattedString):
        # Comments, CDATA, and doctypes are markup, never content.
        return True
    if isinstance(ele, NavigableString):
        # Normalized like ``_convert_text_node`` so a hair-space-only
        # (or NBSP-only) node counts as rendering: that node keeps its
        # non-ASCII whitespace as content (``strip(" ")``), so the
        # rendered-edge walk must not treat it as a boundary.
        return not str(ele).translate(_NEWLINE_TO_SPACE_MAP).strip(" ")
    if not isinstance(ele, Tag):
        return False
    if ele.name in _ATOMIC_TAGS or ele.name in _MEDIA_TAGS:
        return False
    if ele.find("img") is not None:
        return False
    if _is_transparent_span(ele):
        # ``_handle_span`` flattens this wrapper, so it renders exactly what
        # its children render.  A whitespace-only text child counts as
        # rendering, because the whitespace branch turns it into the
        # separating space; a child that renders nothing counts for nothing,
        # so a wrapper around only empty wrappers renders nothing itself.
        return not any(
            not _renders_nothing(child, refs=refs)
            or (
                isinstance(child, NavigableString)
                and not isinstance(child, PreformattedString)
            )
            for child in ele.contents
        )
    return not any(
        not isinstance(s, PreformattedString) and str(s).strip() for s in ele.strings
    )


def _effective_sibling_skipping(
    ele: PageElement,
    *,
    following: bool,
    skip_whitespace: bool,
    skip_nothing_rendering: bool = False,
    refs: bool,
) -> PageElement | None:
    """Walk to the sibling adjacent to *ele* in rendered output order.

    ``_handle_span`` emits nothing and flattens its children, so an element
    that is the only child of a transparent ``<span>`` has no direct sibling
    yet is adjacent to the wrapper's sibling in the output.  Climb through
    such wrappers until a real sibling is found or an opaque boundary (block
    element or root) is reached.

    Whitespace-only ``NavigableString`` siblings carry no rendered content,
    so structural decisions (e.g. a blank line before a following heading)
    must look past them.  ``_needs_separator_before`` and
    ``_needs_separator_after`` intentionally rely on the raw whitespace
    result, so callers there must pass ``skip_whitespace=False``.

    ``skip_nothing_rendering`` additionally steps over elements that render
    nothing, such as an empty ``<span>``.  Whitespace-only text is never
    skipped by that flag: it is what supplies the separation in the first
    place, so replacing it with the element beyond would be wrong.
    """
    node: PageElement = ele
    while True:
        sibling = node.next_sibling if following else node.previous_sibling
        if sibling is None:
            parent = node.parent
            if not isinstance(parent, Tag) or not _is_transparent_span(parent):
                return None
            node = parent
            continue
        if (
            skip_whitespace
            and isinstance(sibling, NavigableString)
            and not sibling.strip()
        ):
            node = sibling
            continue
        if (
            skip_nothing_rendering
            and isinstance(sibling, Tag)
            and _renders_nothing(sibling, refs=refs)
        ):
            node = sibling
            continue
        return sibling


def _rendered_neighbour(
    ele: PageElement, *, following: bool, refs: bool
) -> PageElement | None:
    """Nearest neighbour in rendered order that renders content.

    ``_needs_separator_before`` and ``_needs_separator_after`` ask what
    abuts an emphasis run in the rendered output.  A neighbour that renders
    nothing is not that abutment, so the search continues past it — that is
    what lets ``<b>a</b><span></span><b>b</b>`` keep its two runs apart.
    """
    return _effective_sibling_skipping(
        ele,
        following=following,
        skip_whitespace=False,
        skip_nothing_rendering=True,
        refs=refs,
    )


def _effective_sibling_is_heading(ele: PageElement) -> bool:
    """Check if the effective next sibling is a heading.

    Handles the case where the next sibling is a ``<section>`` wrapper
    containing a heading as a direct child (not nested deeper), and the
    symmetric case where *ele* is the last rendered child of a section and
    the next section begins with a heading.
    """
    node: PageElement = ele
    while True:
        sibling = node.next_sibling
        if sibling is None:
            parent = node.parent
            if isinstance(parent, Tag) and parent.name == "section":
                node = parent
                continue
            return False
        if isinstance(sibling, NavigableString):
            if not sibling.strip():
                node = sibling
                continue
            return False
        if isinstance(sibling, Tag):
            if _HEADER_REGEX.match(sibling.name):
                return True
            if "mw-heading" in frozenset(sibling.get_attribute_list("class")):
                return True
            # <section> wrapper: check only direct children for headings
            # (not recursive, to avoid false positives from nested sections)
            if sibling.name == "section":
                for child in sibling.children:
                    if isinstance(child, Tag) and (
                        _HEADER_REGEX.match(child.name)
                        or "mw-heading" in frozenset(child.get_attribute_list("class"))
                    ):
                        return True
                return False
            return False
        return False


def _in_texhtml(ele: PageElement) -> bool:
    """Check if *ele* is nested inside a ``texhtml`` math span."""
    parent = ele.parent
    while isinstance(parent, Tag):
        if "texhtml" in frozenset(parent.get_attribute_list("class")):
            return True
        parent = parent.parent
    return False
