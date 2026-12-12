"""Table handling and formatting for Wikipedia HTML.

This module has two responsibilities:

1. **TableConverter**: stateless class whose classmethods/staticmethods
   handle HTML table conversion to Markdown (``handle_equation_box``,
   ``handle_standalone_numblk``, ``handle_table``, ``handle_tbody``,
   etc.).  Extracted from ``WikiHtmlConverter``.

2. **Table formatting** (module-level functions): post-processing of
   Markdown pipe tables — column padding (``_reformat_table``),
   blockquoted table alignment (``_reformat_blockquoted_tables``),
   separator cell parsing (``_is_separator_cell``, ``_smart_split_row``).
   These were consolidated from ``utils.py``.
"""

import re
import urllib.parse
from collections.abc import Mapping
from copy import copy
from dataclasses import dataclass

from bs4 import NavigableString, PageElement, Tag

from . import config as _cfg
from .ast_utils import (
    _all_code_span_ranges,
    _all_math_ranges,
    _find_table_blocks,
    _is_in_span,
    _replace_pipes_outside_math,
)
from .template_config import (
    _BLOCKQUOTE_PREFIX_RE,
    _CONSECUTIVE_LEADING_WHITESPACES_REGEX,
    _CONSECUTIVE_NEWLINES_REGEX,
    _INFOBOX_CAPTION_RULES,
    _SEPARATOR_CELL_RE,
    _SIDEBAR_SPEC,
    _TABLE_BLOCKQUOTE_SPECS,
    CellSelector,
    ColumnSplit,
    TableBlockquoteSpec,
)
from .types import _HandlerConfig
from .utils import (
    _ZERO_WIDTH_CHARS_RE,
    _fix_name_maybe,
    _markdown_link_target,
    _plain_fragment,
)

"""Table cell tag names."""
_TD_OR_TH = frozenset({"td", "th"})
"""Text-align style extractor."""
_TEXT_ALIGN_REGEX = re.compile(
    r"\btext-align\s*:\s*(left|center|right)\b", re.IGNORECASE
)
"""Bold font-weight style detector (needed for _handle_tr)."""
_BOLD_FONT_STYLE_REGEX = re.compile(r"\bfont-weight\s*:\s*bold\b", re.IGNORECASE)
"""Tags that can form an equation-box title."""
_EQUATION_BOX_TITLE_TAGS = frozenset({"b", "strong", "i", "em", "span"})
"""Block-level tags that separate an equation-box title from its body."""
_EQUATION_BOX_BODY_BLOCK_TAGS = frozenset(
    {"p", "div", "table", "ul", "ol", "dl", "blockquote", "pre", "figure"}
)


def _is_separator_cell(cell: str) -> bool:
    """Check if a table cell is a GFM separator (e.g. ---, :--, --:, :-:)."""
    return bool(_SEPARATOR_CELL_RE.fullmatch(cell)) and len(cell) >= 3


def _get_separator_alignment(cell: str) -> str:
    """Extract the GFM alignment marker from a separator cell."""
    if cell.startswith(":") and cell.endswith(":"):
        return ":-:"
    if cell.endswith(":"):
        return "--:"
    if cell.startswith(":"):
        return ":--"
    return "---"


def _format_separator_cell(width: int, alignment: str) -> str:
    """Build a separator cell padded to the given column width."""
    width = max(width, 3)
    if alignment == "---":
        return "-" * width
    if alignment == ":--":
        return ":" + "-" * (width - 1)
    if alignment == "--:":
        return "-" * (width - 1) + ":"
    # :-:
    return ":" + "-" * (width - 2) + ":"


def _smart_split_row(line: str) -> list[str] | None:
    """Split a pipe-table row into cells.

    Uses ``_all_math_ranges`` and ``_all_code_span_ranges`` to identify
    pipe characters inside math or code spans so they are not treated as
    cell boundaries.  Also respects backslash-escaped pipes (``\\|``).

    Returns ``None`` if the line is not a valid pipe-table row (must start
    and end with ``|``).
    """
    line = line.rstrip("\n")
    if not (line.startswith("|") and line.endswith("|")):
        return None
    inner = line[1:-1]
    math_ranges = _all_math_ranges(inner)
    code_ranges = _all_code_span_ranges(inner)
    pipes: list[int] = []
    i = 0
    while i < len(inner):
        c = inner[i]
        if c == "\\" and i + 1 < len(inner) and inner[i + 1] == "|":
            i += 2
            continue
        if (
            c == "|"
            and not _is_in_span(i, math_ranges)
            and not _is_in_span(i, code_ranges)
        ):
            pipes.append(i)
        i += 1
    cells: list[str] = []
    start = 0
    for p in pipes:
        cells.append(_ZERO_WIDTH_CHARS_RE.sub("", inner[start:p].strip()))
        start = p + 1
    cells.append(_ZERO_WIDTH_CHARS_RE.sub("", inner[start:].strip()))
    return cells


def _reformat_table_block(block: list[str]) -> list[str]:
    """Reformat a single pipe-table block with columns padded to the widest cell per column."""
    if len(block) < 2:
        return block
    parsed: list[list[str]] = []
    sep_indices: list[int] = []
    for i, line in enumerate(block):
        cells = _smart_split_row(line)
        if cells is None:
            return block
        parsed.append(cells)
        if len(cells) > 0 and all(_is_separator_cell(c) for c in cells):
            sep_indices.append(i)
    if not sep_indices:
        return block
    ncols = max(len(cells) for cells in parsed)
    alignments: list[str] = []
    for j in range(ncols):
        sep_row_idx = sep_indices[0]
        sep_cell = parsed[sep_row_idx][j] if j < len(parsed[sep_row_idx]) else ""
        alignments.append(_get_separator_alignment(sep_cell))
    col_widths = [0] * ncols
    for i, cells in enumerate(parsed):
        if i in sep_indices:
            continue
        for j in range(len(cells)):
            col_widths[j] = max(col_widths[j], len(cells[j]))
    col_widths = [max(w, 3) for w in col_widths]
    result: list[str] = []
    for i, cells in enumerate(parsed):
        padded = list(cells)
        while len(padded) < ncols:
            padded.append("")
        if i in sep_indices:
            sep_cells = [
                _format_separator_cell(col_widths[j], alignments[j])
                for j in range(ncols)
            ]
            result.append("| " + " | ".join(sep_cells) + " |")
        else:
            data_cells = [
                _cfg._JUSTIFY_MAP[alignments[j]](padded[j], col_widths[j])
                for j in range(ncols)
            ]
            result.append("| " + " | ".join(data_cells) + " |")
    return result


def _reformat_blockquoted_tables(text: str) -> str:
    """Align pipe tables nested inside blockquotes."""
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = _BLOCKQUOTE_PREFIX_RE.match(line)
        if m and line[m.end() :].startswith("|"):
            prefix = m.group(0)
            j = i
            run: list[str] = []
            while j < len(lines):
                cur = lines[j]
                cm = _BLOCKQUOTE_PREFIX_RE.match(cur)
                if cm and cm.group(0) == prefix and cur[cm.end() :].startswith("|"):
                    run.append(cur[cm.end() :])
                    j += 1
                else:
                    break
            reformatted = _reformat_table_block(run)
            out.extend(prefix + r for r in reformatted)
            i = j
        else:
            out.append(line)
            i += 1
    return "\n".join(out)


def _reformat_table(text: str) -> str:
    """Reformat all pipe-table blocks in _text_ with columns padded to the widest cell per column."""
    text = _reformat_blockquoted_tables(text)
    table_blocks = _find_table_blocks(text)
    if not table_blocks:
        return text
    aligned: list[tuple[int, int]] = []
    for start, end in sorted(table_blocks):
        newline = text.find("\n", end)
        aligned.append((start, len(text) if newline < 0 else newline + 1))
    table_blocks = []
    for start, end in aligned:
        if table_blocks and start <= table_blocks[-1][1]:
            table_blocks[-1] = (table_blocks[-1][0], max(table_blocks[-1][1], end))
        else:
            table_blocks.append((start, end))
    parts: list[str] = []
    prev_end = 0
    for start, end in table_blocks:
        if start < prev_end:
            continue
        parts.append(text[prev_end:start])
        block_text = text[start:end]
        lines = block_text.split("\n")
        first = 0
        while first < len(lines) and not lines[first].startswith("|"):
            first += 1
        last = len(lines) - 1
        while last >= first and not lines[last].startswith("|"):
            last -= 1
        if first <= last:
            if first > 0:
                parts.append("\n".join(lines[:first]) + "\n")
            table_slice = lines[first : last + 1]
            reformatted: list[str] = []
            i = 0
            while i < len(table_slice):
                if table_slice[i].startswith("|"):
                    j = i
                    while j < len(table_slice) and table_slice[j].startswith("|"):
                        j += 1
                    sub_block = _reformat_table_block(table_slice[i:j])
                    reformatted.extend(sub_block)
                    i = j
                else:
                    reformatted.append(table_slice[i])
                    i += 1
            parts.append("\n".join(reformatted))
            trailing = lines[last + 1 :]
            if trailing:
                parts.append("\n" + "\n".join(trailing))
        else:
            parts.append(block_text)
        prev_end = end
    parts.append(text[prev_end:])
    return "".join(parts)


@dataclass(frozen=True)
class _BlockquoteShape:
    """A matched blockquote table shape and the cells it selects."""

    spec: TableBlockquoteSpec
    title_cell: Tag
    navbar_cell: Tag
    content_cell: Tag
    inner_table: Tag


def _set_text_align(cell: Tag, align: str) -> None:
    """Append ``text-align`` to *cell*'s style unless it already declares one."""
    style = str(cell.get("style", ""))
    if _TEXT_ALIGN_REGEX.search(style):
        return
    cell["style"] = f"{style}text-align: {align};"


def _propagate_text_align(inner_table: Tag, container: Tag) -> None:
    """Copy the nearest declared ``text-align`` onto *inner_table*.

    ``text-align`` inherits, so a widget that centers its own text centers
    the tables it contains.  ``_cell_alignment`` stops its cascade at the
    nearest ``<table>``, so the widget's declaration is copied onto that
    table instead.  The walk stops at *container*: an alignment declared
    above the matched widget is page styling and must not reach the table.
    """
    if _TEXT_ALIGN_REGEX.search(str(inner_table.get("style", ""))):
        return
    for element in inner_table.parents:
        if not isinstance(element, Tag):
            continue
        if match := _TEXT_ALIGN_REGEX.search(str(element.get("style", ""))):
            _set_text_align(inner_table, match[1])
            return
        if element is container:
            return


def _strip_cell_bold(cell: Tag) -> None:
    """Remove ``font-weight: bold`` from *cell*'s style.

    Wikipedia equation-number cells are bolded at the cell level *and* on the
    inner reference span; the cell-level bold is redundant and would otherwise
    double-wrap the number as ``____N____``. Drop it so only the span's bold
    survives. The style attribute is removed entirely when emptied.
    """
    style = str(cell.get("style", ""))
    stripped = _BOLD_FONT_STYLE_REGEX.sub("", style).strip().rstrip(";").strip()
    if stripped:
        cell["style"] = stripped
    else:
        cell.attrs.pop("style", None)


def _rewrite_equation_number_cell(cell: Tag, *, anchor_id: str | None = None) -> None:
    """Rewrite an equation-number cell to produce ``__\\([N](#math%20N)\\)__``.

    The cell contains a self-link ``<a href=./Page#math_N>N</a>``.
    This method rewrites it to a bold, fragment-only link wrapped in
    escaped parentheses, matching the expected Wikipedia equation
    reference format.

    When *anchor_id* is provided, an ``<a id="...">`` tag is
    prepended inside the cell so prose links to the equation resolve.
    """
    link = cell.find("a", href=True)
    if not isinstance(link, Tag):
        return
    href = str(link.get("href", ""))
    if "#" not in href:
        return
    frag = href.split("#", 1)[1]
    if not re.fullmatch(r"math[_.].+", frag):
        return
    # Normalize: math_7 -> math%207
    norm_frag = frag.replace("_", "%20")
    text = link.get_text(strip=True)
    # Clear the cell and rebuild: __\([text](#norm_frag)\)__
    cell.clear()
    if anchor_id:
        anchor = cell.new_tag("a", attrs={"id": anchor_id})
        cell.append(anchor)
        cell.append(NavigableString("\xa0"))
    bold = cell.new_tag("b")
    open_paren = cell.new_string("(")
    new_link = cell.new_tag("a", href=f"#{norm_frag}")
    new_link.string = text
    close_paren = cell.new_string(")")
    bold.append(open_paren)
    bold.append(new_link)
    bold.append(close_paren)
    cell.append(bold)


def _rewrite_table_equation_cells(table: Tag) -> None:
    """Rewrite equation-number cells in any table to ``__\\([N](#math%20N)\\)__``.

    Scans all ``<td>`` elements for a single self-link to an equation
    anchor and rewrites it to bold, fragment-only link with escaped
    parentheses.
    """
    for td in table.find_all("td"):
        children = [
            c
            for c in td.children
            if not isinstance(c, NavigableString) or str(c).strip()
        ]
        if len(children) != 1 or not isinstance(children[0], Tag):
            continue
        link = children[0]
        if link.name != "a" or "mw-selflink-fragment" not in (link.get("class") or []):
            continue
        href = str(link.get("href", ""))
        if "#" not in href:
            continue
        frag = href.split("#", 1)[1]
        if not re.fullmatch(r"math[_.].+", frag):
            continue
        norm_frag = frag.replace("_", "%20")
        text = link.get_text(strip=True)
        td.clear()
        bold = td.new_tag("b")
        open_paren = td.new_string("(")
        new_link = td.new_tag("a", href=f"#{norm_frag}")
        new_link.string = text
        close_paren = td.new_string(")")
        bold.append(open_paren)
        bold.append(new_link)
        bold.append(close_paren)
        td.append(bold)


def _find_box_title(
    ele: Tag, *, has_numblk: bool
) -> list[Tag | NavigableString] | None:
    """Detect the leading title of a box div without extracting it.

    The title is the run of leading inline nodes (bare text and inline
    tags such as ``<b>``/``<strong>``) before the first block-level
    body element (e.g. ``<p>``) or numblk table.  This captures a title
    followed by a trailing parenthetical text run, e.g.
    ``<b>Routhian</b> (n + s degrees of freedom)``, so the whole run can
    be merged into the header cell.  Returns None when the box has no
    distinct title (e.g. pure equation content).
    """
    title_nodes: list[Tag | NavigableString] = []
    for child in list(ele.children):
        if isinstance(child, NavigableString):
            if not child.strip():
                continue
            if not has_numblk and not any(
                isinstance(sib, Tag) and sib.name in _EQUATION_BOX_BODY_BLOCK_TAGS
                for sib in ele.children
            ):
                return None
            title_nodes.append(child)
            continue
        if isinstance(child, Tag) and child.name in _EQUATION_BOX_TITLE_TAGS:
            title_nodes.append(child)
            continue
        return title_nodes if title_nodes else None
    return title_nodes if title_nodes else None


def _equation_box_title(ele: Tag, *, has_numblk: bool) -> list[Tag | NavigableString]:
    """Extract the leading title of an equation-box div.

    The title is the run of leading inline nodes (bare text and inline
    tags such as ``<b>``/``<strong>``) before the first block-level
    body element or numblk table.  The title nodes are removed from
    *ele* so the remaining children form the body.  Returns an empty
    list when the box has no distinct title (e.g. pure equation
    content).
    """
    title = _find_box_title(ele, has_numblk=has_numblk)
    if title is None:
        return []
    for node in title:
        node.extract()
    return title


class TableConverter:
    """Stateless table-to-Markdown conversion utilities.

    All methods are ``@classmethod`` or ``@staticmethod``.  Methods that
    modify the BeautifulSoup tree receive the ``soup`` object as an
    explicit parameter.
    """

    _BlockquoteShape = _BlockquoteShape

    # -- Handlers mirroring WikiHtmlConverter._handle_* --

    @classmethod
    def handle_table(
        cls,
        ele: Tag,
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,
    ) -> _HandlerConfig | None:
        """Handle ``<table>`` elements, integrating caption as a header row.

        A non-empty ``<caption>`` becomes the Markdown header row when the
        table's first structural row is not an all-``<th>`` row.  When that
        row *is* all-``<th>`` (a genuine column-header table), Markdown has
        no second header row to give the caption, so the caption is hoisted
        above the table as a bold paragraph and the ``<th>`` row keeps the
        header position.  ``infobox-header`` divider rows inside an
        ``infobox`` table are section labels, not column headers, and never
        trigger the hoist.

        Parameters
        ----------
        ele:
            The ``<table>`` element.
        classes:
            Unused, kept for API compatibility with the dispatch signature.
        soup:
            The root BeautifulSoup object used to create new tags.
        """
        caption = ele.find("caption", recursive=False)
        if caption is None:
            return None

        caption_text = caption.get_text(strip=True)
        if not caption_text:
            caption.decompose()
            return None

        is_infobox = "infobox" in ele.get_attribute_list("class")

        # Find the first structural header row to determine column layout.
        target_tr: Tag | None = None
        for tr in ele.find_all("tr"):
            cells = [
                c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]
            if cells and all(c.name == "th" for c in cells):
                if is_infobox and all(
                    "infobox-header" in c.get_attribute_list("class") for c in cells
                ):
                    # Group divider: a section label within the infobox, not
                    # a column header competing with the caption.
                    continue
                # A genuine column-header row owns Markdown's single header
                # row.  Hoist the caption above the table as a bold
                # paragraph so the title survives and the headers keep
                # their semantics.
                hoisted = soup.new_tag("p")
                bold = soup.new_tag("b")
                for child in caption.children:
                    if isinstance(child, Tag) or (
                        isinstance(child, NavigableString) and child.strip()
                    ):
                        bold.append(copy(child))
                hoisted.append(bold)
                caption.insert_before(hoisted)
                caption.decompose()
                return None
            if any(c.name == "th" for c in cells):
                target_tr = tr
                break

        if target_tr is None:
            return None

        # Build a caption row with all <td> cells.
        cells = [
            c for c in target_tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
        ]
        caption_tr = soup.new_tag("tr")
        has_data_cell = False

        for cell in cells:
            new_cell = soup.new_tag("td")
            if cell.name == "td" and not has_data_cell:
                # First data column: prepend bold caption.
                bold = soup.new_tag("b")
                for child in caption.children:
                    if isinstance(child, Tag) or (
                        isinstance(child, NavigableString) and child.strip()
                    ):
                        bold.append(copy(child))
                new_cell.append(bold)
                new_cell.append(" ")
                has_data_cell = True
            else:
                # Header columns & extra data columns: zero-width space to
                # survive _filter_table_cells while rendering invisibly.
                new_cell.string = "\u200b"
            caption_tr.append(new_cell)

        # Mark caption row explicitly for alignment detection.
        caption_tr["data-caption-row"] = "true"

        if is_infobox:
            # Insert the caption row as the FIRST row of the table body so
            # the caption/header sits above the image row and dividers,
            # rather than before the first mixed row (which would bury it
            # after them).
            tbody = ele.find("tbody", recursive=False)
            anchor = tbody if isinstance(tbody, Tag) else ele
            first_tr = anchor.find("tr", recursive=False)
            if first_tr is None:
                anchor.append(caption_tr)
            else:
                first_tr.insert_before(caption_tr)
        else:
            # Insert caption row before the original first header row.
            target_tr.insert_before(caption_tr)

        caption.decompose()
        return None

    @staticmethod
    def _select_cell(trs: list[Tag], selector: CellSelector) -> Tag | None:
        """Return the single cell a selector names, or ``None``."""
        if selector.row >= len(trs):
            return None
        cell = TableConverter._single_cell(trs[selector.row])
        if cell is None:
            return None
        if selector.row_classes and not selector.row_classes & set(
            cell.get_attribute_list("class")
        ):
            return None
        return cell

    @staticmethod
    def _single_cell(tr: Tag) -> Tag | None:
        """Return the only ``<td>``/``<th>`` child of *tr*, or ``None``."""
        cells = [c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH]
        return cells[0] if len(cells) == 1 else None

    @classmethod
    def _substantial_inner_table(cls, cell: Tag, min_rows: int) -> Tag | None:
        """Return the cell's first descendant table with at least *min_rows*."""
        for inner in cell.find_all("table"):
            if len(cls._table_rows(inner)) >= min_rows:
                return inner
        return None

    @classmethod
    def _blockquote_table_shape(cls, tbody: Tag) -> _BlockquoteShape | None:
        """Return the configured table shape this ``<tbody>`` matches.

        Shapes come from ``_TABLE_BLOCKQUOTE_SPECS`` in declaration order, so
        the most specific trigger class list wins.  A shape matches when the
        table carries a trigger class, the row count and each selected row
        class agree, and the content cell holds a table of at least the
        configured height.
        """
        table = tbody.find_parent("table")
        if table is None:
            return None
        classes = set(table.get_attribute_list("class"))
        trs = tbody.find_all("tr", recursive=False)
        for spec in _TABLE_BLOCKQUOTE_SPECS:
            if not spec.trigger_classes & classes:
                continue
            if len(trs) != spec.required_tr_count:
                continue
            title_cell = cls._select_cell(trs, spec.title)
            navbar_cell = cls._select_cell(trs, spec.navbar)
            content_cell = cls._select_cell(trs, spec.content)
            if title_cell is None or navbar_cell is None or content_cell is None:
                continue
            inner_table = cls._substantial_inner_table(
                content_cell, spec.min_inner_table_rows
            )
            if inner_table is None:
                continue
            return _BlockquoteShape(
                spec=spec,
                title_cell=title_cell,
                navbar_cell=navbar_cell,
                content_cell=content_cell,
                inner_table=inner_table,
            )
        return None

    @staticmethod
    def _www_href_parts(href: str) -> tuple[str, str]:
        """Split a Wikipedia link href into ``(page_title, fragment)``."""
        for prefix in (f"{_cfg._WIKI_HOST_URL}/wiki/", "/wiki/"):
            if href.startswith(prefix):
                href = href[len(prefix) :]
                break
        page, _, fragment = href.partition("#")
        page = urllib.parse.unquote(page).replace("_", " ")
        return page, _plain_fragment(fragment) if fragment else ""

    @classmethod
    def _title_link_markdown(
        cls, anchor: Tag, *, names_map: Mapping[str, str] | None = None
    ) -> str:
        """Render one anchor as the relative Markdown link the pipeline uses."""
        page, fragment = cls._www_href_parts(str(anchor.get("href", "")))
        if not page:
            return anchor.get_text(strip=True)
        page_md = _fix_name_maybe(page, replace_underscores=True, names_map=names_map)
        fragment_md = (
            _fix_name_maybe(fragment, replace_underscores=True, names_map=names_map)
            if fragment
            else ""
        )
        return (
            f"[{anchor.get_text(strip=True)}]"
            f"({_markdown_link_target(page_md, fragment_md)})"
        )

    @classmethod
    def _inline_links_markdown(
        cls, element: Tag, *, names_map: Mapping[str, str] | None = None
    ) -> str:
        """Render an element's text and anchors as one Markdown line."""
        parts: list[str] = []
        for child in element.children:
            if isinstance(child, NavigableString):
                text = child.strip()
                if text:
                    parts.append(text)
            elif isinstance(child, Tag) and child.name == "a":
                parts.append(cls._title_link_markdown(child, names_map=names_map))
        return " ".join(parts)

    @staticmethod
    def _link_comment(cell: Tag | None) -> str:
        """Build the v/t/e link comment from a cell's anchors."""
        if cell is None:
            return ""
        parts = [f"- [{a.get_text()}]({a.get('href', '')})" for a in cell.find_all("a")]
        return f"<!-- {' '.join(parts)} -->" if parts else ""

    @staticmethod
    def _style_contains(style: str, needles: tuple[str, ...]) -> bool:
        """Return whether every needle appears in a style attribute."""
        return all(needle in style for needle in needles)

    @classmethod
    def _blockquote_title_md(
        cls, shape: _BlockquoteShape, *, names_map: Mapping[str, str] | None
    ) -> str:
        """Read a shape's title using the strategy its spec names."""
        selector = shape.spec.title
        if selector.element == "styled_div":
            for div in shape.title_cell.find_all("div"):
                if cls._style_contains(
                    str(div.get("style", "")), selector.style_contains
                ):
                    return cls._inline_links_markdown(div, names_map=names_map)
            return re.sub(r"^vte\s*", "", shape.title_cell.get_text()).strip()
        if selector.element == "first_link":
            anchor = shape.title_cell.find("a")
            if isinstance(anchor, Tag):
                return cls._title_link_markdown(anchor, names_map=names_map)
        return shape.title_cell.get_text(strip=True)

    @classmethod
    def _extract_blockquote_header(
        cls,
        shape: _BlockquoteShape,
        *,
        names_map: Mapping[str, str] | None = None,
    ) -> tuple[str, str]:
        """Return the blockquote title and the navbar link comment."""
        return (
            cls._blockquote_title_md(shape, names_map=names_map),
            cls._link_comment(shape.navbar_cell),
        )

    @staticmethod
    def _blockquote_head(link_comment: str, title_md: str) -> list[str]:
        """Return the blockquote header lines for a comment and a title."""
        lines: list[str] = []
        if link_comment:
            lines.extend([f"> {link_comment}", ">"])
        if title_md:
            lines.extend([f"> __{title_md}__", ">"])
        return lines

    @classmethod
    def _blockquote_wrap_table(cls, s: str, *, link_comment: str, title_md: str) -> str:
        """Wrap a rendered Markdown table in a blockquote with its header.

        The table's own separator row is kept as rendered; alignment is
        derived before this point and padding happens afterwards in
        ``_reformat_blockquoted_tables``.
        """
        body = [f"> {line}" if line.strip() else ">" for line in s.strip().split("\n")]
        return "\n".join([*cls._blockquote_head(link_comment, title_md), *body])

    @classmethod
    def _blockquote_wrap(
        cls,
        s: str,
        *,
        shape: _BlockquoteShape,
        link_comment: str,
        title_md: str,
        section_headers: list[str],
    ) -> str:
        """Wrap rendered inner-table output in the shape's blockquote form."""
        if shape.spec.split is None:
            return cls._blockquote_wrap_table(
                s, link_comment=link_comment, title_md=title_md
            )
        return cls._blockquote_wrap_split(
            s,
            link_comment=link_comment,
            title_md=title_md,
            split=shape.spec.split,
            section_headers=section_headers,
        )

    @classmethod
    def _promote_first_row_to_header(cls, table: Tag) -> None:
        """Turn a ``<td>``-only first row into a ``<th>`` header row.

        The row labels the table's columns.  Without this the rendered
        Markdown table starts with the empty header row that
        ``_ensure_th_less_header_row`` synthesizes for a ``<th>``-less table.
        Cell styles are untouched, so alignment derivation is unchanged.
        """
        rows = cls._table_rows(table)
        if not rows:
            return
        cells = [
            c for c in rows[0].children if isinstance(c, Tag) and c.name in _TD_OR_TH
        ]
        if not cells or any(cell.name == "th" for cell in cells):
            return
        for cell in cells:
            cell.name = "th"

    @staticmethod
    def _extract_section_headers(inner_table: Tag) -> list[str]:
        """Remove and return the bold section-header texts of a split layout.

        The split layout labels its column groups with CSS-bold ``<td>`` cells
        in the first row of the inner table.  Removing them leaves a header
        row that converts to a Markdown table.
        """
        tbody = inner_table.find("tbody", recursive=False)
        container = tbody if tbody is not None else inner_table
        rows = container.find_all("tr", recursive=False)
        if not rows:
            return []
        bold_cells = [
            cell
            for cell in rows[0].children
            if isinstance(cell, Tag)
            and cell.name == "td"
            and _BOLD_FONT_STYLE_REGEX.search(str(cell.get("style", "")))
        ]
        headers = [cell.get_text(strip=True) for cell in bold_cells]
        for cell in bold_cells:
            cell.extract()
        return headers

    @classmethod
    def _blockquote_wrap_split(
        cls,
        s: str,
        *,
        link_comment: str,
        title_md: str,
        split: ColumnSplit,
        section_headers: list[str],
    ) -> str:
        """Wrap rendered split-layout content in a blockquote with two tables.

        The pipeline renders the inner wikitable as a single Markdown table
        with grouped columns.  This method splits each data row into two
        groups, constructs separate Markdown tables, and wraps every line in
        a blockquote prefix (``> ``).
        """
        first_header = section_headers[0] if section_headers else ""
        second_header = section_headers[1] if len(section_headers) > 1 else ""
        lines = cls._blockquote_head(link_comment, title_md)
        if first_header:
            lines.extend([f"> __{first_header}__", ">"])

        header_row: list[str] = []
        data_rows: list[list[str]] = []

        for row in s.split("\n"):
            row = row.strip()
            if not row:
                continue
            cells = _smart_split_row(row)
            if cells is None:
                continue
            # Replace zero-width-space separator filler with empty string.
            cells = ["" if c == "\u200b" else c for c in cells]
            if not cells:
                continue
            # Skip alignment rows (cells contain only dashes).
            if all(c.replace("-", "").replace(":", "") == "" for c in cells):
                continue
            # Detect header row: first row with ≥ 3 cells.
            if not header_row and len(cells) >= 3:
                header_row = cells
                continue
            if len(cells) >= 3:
                data_rows.append(cells)

        def _pick(cells: list[str], indices: tuple[int, ...]) -> list[str]:
            """Select columns by index, returning empty string for missing."""
            return [cells[i] if i < len(cells) else "" for i in indices]

        def _fmt(cells: list[str]) -> str:
            """Format a list of cell values as a pipe-table row."""
            return f"> | {' | '.join(c if c else ' ' for c in cells)} |"

        # Build linear/first table.
        if header_row:
            lin_cols = _pick(header_row, split.first_indices)
            sep_cells = [_format_separator_cell(3, ":-:") for _ in lin_cols]
            lines.append(_fmt(lin_cols))
            lines.append(f"> | {' | '.join(sep_cells)} |")
        for row_cells in data_rows:
            lines.append(_fmt(_pick(row_cells, split.first_indices)))

        if second_header:
            lines.append(">")
            lines.append(f"> __{second_header}__")
            lines.append(">")

        # Build angular/second table.
        if header_row:
            ang_cols = _pick(header_row, split.second_indices)
            sep_cells = [_format_separator_cell(3, ":-:") for _ in ang_cols]
            lines.append(_fmt(ang_cols))
            lines.append(f"> | {' | '.join(sep_cells)} |")
        for row_cells in data_rows:
            lines.append(_fmt(_pick(row_cells, split.second_indices)))

        return "\n".join(lines)

    @classmethod
    def handle_tbody(
        cls,
        ele: Tag,
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,
        *,
        names_map: Mapping[str, str] | None = None,
    ) -> _HandlerConfig:
        """Handle ``<tbody>`` table body elements.

        Parameters
        ----------
        ele:
            The ``<tbody>`` element.
        classes:
            Unused, kept for API compatibility.
        soup:
            The root BeautifulSoup object used to create new tags.
        names_map:
            Optional name map for resolving Wikipedia titles to local
            stems.  Passed through to the navbox blockquote header
            extractor.
        """
        # Check for a configured table-blockquote shape before flattening.
        shape = cls._blockquote_table_shape(ele)
        if shape is not None:
            inner_table = shape.inner_table
            container = ele.find_parent("table")
            if container is not None:
                _propagate_text_align(inner_table, container)
            inner_table.extract()
            section_headers = (
                cls._extract_section_headers(inner_table)
                if shape.spec.has_section_headers
                else []
            )
            cls._promote_first_row_to_header(inner_table)
            ele.append(inner_table)
            for tr in ele.find_all("tr", recursive=False):
                tr.extract()
            title_md, link_comment = cls._extract_blockquote_header(
                shape, names_map=names_map
            )
            cls._flatten_nested_tables(ele, soup)
            cls._normalize_table_cells(ele, soup)

            def _wrap(s: str) -> str:
                """Wrap the inner table output in the blockquote form."""
                result = cls._blockquote_wrap(
                    s,
                    shape=shape,
                    link_comment=link_comment,
                    title_md=title_md,
                    section_headers=section_headers,
                )
                return result + "\n\n" if result else result

            return _HandlerConfig(
                full_result=True,
                prefix="",
                suffix="\n\n",
                process_strings=_wrap,
            )
        cls._flatten_nested_tables(ele, soup)
        cls._transform_infobox_caption_rows(ele, soup)
        cls._normalize_table_cells(ele, soup)
        cls._bold_infobox_dividers(ele, soup)
        cls._ensure_th_less_header_row(ele, soup)
        cls._merge_header_rows(ele, soup)
        cls._transform_sidebar_rows(ele, soup)
        cls._insert_mixed_alignment_rows(ele, soup)
        has_thead = ele.find_previous_sibling("thead") is not None
        return _HandlerConfig(prefix="" if has_thead else "\n", suffix="\n\n")

    @classmethod
    def handle_thead(
        cls,
        ele: Tag,
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,
    ) -> _HandlerConfig:
        """Handle ``<thead>`` table head elements.

        Parameters
        ----------
        ele:
            The ``<thead>`` element.
        classes:
            Unused, kept for API compatibility.
        soup:
            The root BeautifulSoup object used to create new tags.
        """
        cls._normalize_table_cells(ele, soup)
        cls._merge_header_rows(ele, soup)
        return _HandlerConfig(prefix="\n", suffix="")

    @classmethod
    def handle_tr(
        cls,
        ele: Tag,
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,
    ) -> _HandlerConfig:
        """Handle ``<tr>`` table row elements.

        Parameters
        ----------
        ele:
            The ``<tr>`` element.
        classes:
            Unused, kept for API compatibility.
        soup:
            The root BeautifulSoup object used to create new tags.
        """
        joiner = " | "
        prefix = "| "
        suffix = " |\n"

        for child in list(ele.children):
            if isinstance(child, NavigableString) and not child.strip():
                child.extract()

        tag_cells = [
            child
            for child in ele.children
            if isinstance(child, Tag) and child.name in _TD_OR_TH
        ]

        total_colspan = sum(int(str(c.get("colspan", "1"))) for c in tag_cells)

        # Check for alignment marker row (from _insert_mixed_alignment_rows).
        is_alignment_row = any(c.get("data-alignment-row") for c in [ele])
        if is_alignment_row:
            markers: list[str] = []
            for c in tag_cells:
                a = c.get("data-align", "---")
                markers.append(a if isinstance(a, str) else "---")
            return _HandlerConfig(
                full_result=True,
                prefix="",
                suffix="",
                process_strings=lambda _: f"| {' | '.join(markers)} |\n",
            )

        if tag_cells and all(child.name == "th" for child in tag_cells):
            table = ele.find_parent("table")
            has_scope_row = (
                table is not None and table.find("th", scope="row") is not None
            )

            # Determine alignment from content cells (majority rule),
            # then override with explicit <th> alignment only for columns
            # that have zero <td> cells.
            alignments, cols_with_data = (
                cls._td_cell_alignments(table) if table else ([], set())
            )
            for i, child in enumerate(tag_cells):
                header_align = cls._cell_alignment(child)
                if header_align != "---" and i not in cols_with_data:
                    # Header has explicit alignment & column has no <td> data
                    # → override content default.
                    while len(alignments) <= i:
                        alignments.append("---")
                    alignments[i] = header_align
            # Ensure at least as many alignments as cells.
            while len(alignments) < len(tag_cells):
                alignments.append("---")

            if has_scope_row and alignments:
                alignments[0] = "--:"
            suffix += f"| {' | '.join(alignments)} |\n"
        else:
            for child in ele.children:
                if isinstance(child, Tag) and child.name == "th":
                    if not _BOLD_FONT_STYLE_REGEX.search(str(child.get("style", ""))):
                        new_b = soup.new_tag("b")
                        for child_child in child.contents[:]:
                            new_b.append(child_child.extract())
                        child.append(new_b)
        return _HandlerConfig(
            joiner=joiner,
            prefix=prefix,
            suffix=suffix,
            process_strings=lambda s: cls._filter_table_cells(
                s, total_colspan=total_colspan
            ),
        )

    @classmethod
    def handle_td(
        cls,
        ele: Tag,  # noqa: ARG003
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,  # noqa: ARG003
    ) -> _HandlerConfig:
        """Dispatch ``<td>`` table cell elements.

        Parameters are kept for API compatibility with the dispatch
        signature even though only the return value matters.
        """
        return _HandlerConfig(process_strings=cls.process_table_cell)

    @classmethod
    def handle_th(
        cls,
        ele: Tag,  # noqa: ARG003
        classes: frozenset[str],  # noqa: ARG003
        soup: Tag,  # noqa: ARG003
    ) -> _HandlerConfig:
        """Dispatch ``<th>`` table header cell elements.

        Parameters are kept for API compatibility with the dispatch
        signature even though only the return value matters.
        """
        return _HandlerConfig(process_strings=cls.process_table_cell)

    # -- Soup-mutating helpers --

    @classmethod
    def _transform_infobox_caption_rows(cls, ele: Tag, soup: Tag) -> None:
        """Rewrite ``infobox-above`` / ``infobox-image`` rows as caption-style rows.

        An ``infobox-above`` ``<th colspan="2">`` title row is converted
        into a two-``<td>`` row: an empty zero-width-space column followed
        by a ``<b>``-wrapped copy of the original cell's children.  An
        ``infobox-image`` ``<td>`` row is converted into a two-``<td>`` row
        with an empty zero-width-space column followed by the original
        cell's children (image + ``infobox-caption`` div).  Both new rows
        are marked ``data-caption-row="true"`` so alignment detection and
        ``_td_cell_alignments`` skip them, mirroring the ``<caption>``
        handling in ``handle_table``.
        """
        for tr in tuple(ele.find_all("tr")):
            cells = [
                c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]
            if len(cells) != 1:
                continue
            cell = cells[0]
            cell_classes = cell.get_attribute_list("class")

            for rule in _INFOBOX_CAPTION_RULES:
                if cell.name == rule.cell_tag and rule.cell_class in cell_classes:
                    new_tr = soup.new_tag("tr")
                    col1 = soup.new_tag("td")
                    col1.string = "\u200b"
                    col2 = soup.new_tag("td")
                    if rule.wrap_tag is not None:
                        wrapper = soup.new_tag(rule.wrap_tag)
                        for child in tuple(cell.children):
                            wrapper.append(child.extract())
                        col2.append(wrapper)
                        col2.append(" ")
                    else:
                        for child in tuple(cell.children):
                            col2.append(child.extract())
                    new_tr.append(col1)
                    new_tr.append(col2)
                    new_tr["data-caption-row"] = "true"
                    if rule.cell_class == "infobox-above":
                        new_tr["data-caption-title"] = "true"
                    tr.replace_with(new_tr)
                    break

    @classmethod
    def _bold_infobox_dividers(cls, ele: Tag, soup: Tag) -> None:
        """Bold ``infobox-header`` group-divider cells.

        Group dividers (``<th class="infobox-header">``) render as ordinary
        all-``<th>`` rows, whose cells are not auto-bolded like mixed-row
        ``<th>`` cells.  Wrapping their content in ``<b>`` makes each divider
        read as a bold label row (``| __General__ | … |``) in the output.
        """
        table = ele if ele.name == "table" else ele.find_parent("table")
        if not isinstance(table, Tag) or "infobox" not in table.get_attribute_list(
            "class"
        ):
            return
        for cell in ele.find_all("th"):
            if "infobox-header" not in cell.get_attribute_list("class"):
                continue
            if cell.find("b") is not None:
                continue
            bold = soup.new_tag("b")
            for child in list(cell.contents):
                bold.append(child.extract() if isinstance(child, Tag) else child)
            cell.append(bold)

    @classmethod
    def _normalize_table_cells(cls, ele: Tag, soup: Tag) -> None:
        """Normalize table cell layout for consistent column count.

        Expands ``colspan`` and ``rowspan`` attributes by inserting
        duplicate or filler cells so that every row has the same number
        of visible cells.
        """
        for tdh in tuple(ele.find_all(_TD_OR_TH)):
            assert isinstance(tdh, Tag)
            col_span = str(tdh.get("colspan", "1"))
            try:
                col_span = int(col_span)
            except ValueError:
                pass
            else:
                tdh["colspan"] = "1"
                tdh["data-orig-colspan"] = str(col_span)
                navbox = any(
                    isinstance(p, Tag) and "navbox" in (p.get("class") or [])
                    for p in tdh.parents
                )
                for _ in range(1, col_span):
                    new_tdh = copy(tdh)
                    if "style" in new_tdh.attrs:
                        del new_tdh.attrs["style"]
                    new_tdh.clear()
                    if not navbox:
                        new_tdh.string = "<"
                    if navbox:
                        tdh.insert_before(new_tdh)
                    else:
                        tdh.insert_after(new_tdh)
                if navbox and "style" in tdh.attrs:
                    style = str(tdh.get("style", ""))
                    tdh["style"] = re.sub(
                        r"\btext-align\s*:\s*[^;]+;?\s*",
                        "",
                        style,
                    ).strip()
                    if not tdh["style"]:
                        del tdh.attrs["style"]
        for tdh in tuple(ele.find_all(("th", "td"))):
            assert isinstance(tdh, Tag)
            row_span = str(tdh.get("rowspan", "1"))
            try:
                row_span = int(row_span)
            except ValueError:
                pass
            else:
                if (current_row := tdh.parent) is not None:
                    col_idx = current_row.index(tdh)
                    tdh["rowspan"] = "1"
                    orig_colspan = int(str(tdh.get("data-orig-colspan", "1") or "1"))
                    navbox = any(
                        isinstance(p, Tag) and "navbox" in (p.get("class") or [])
                        for p in tdh.parents
                    )
                    for _ in range(1, row_span):
                        next_tr = current_row.find_next_sibling("tr")
                        if next_tr is None:
                            break
                        current_row = next_tr
                        # Insert filler cells to occupy the column position(s)
                        # covered by the rowspan from a previous row.
                        marker = (
                            "\u200b" if navbox else ("^<" if orig_colspan > 1 else "^")
                        )
                        for _ in range(orig_colspan):
                            new_tdh = soup.new_tag("td")
                            new_tdh.string = marker
                            new_tdh["data-filler-cell"] = "true"
                            current_row.insert(col_idx, new_tdh)

    @classmethod
    def _merge_header_rows(cls, ele: Tag, soup: Tag) -> None:
        """Merge consecutive header rows in ``<tbody>`` into a single row.

        Infobox tables are exempt: their leading ``infobox-image`` row and
        ``infobox-header`` divider are distinct sections, not a multi-row
        column header, so merging would fuse them into one bogus header.
        """
        table = ele if ele.name == "table" else ele.find_parent("table")
        if isinstance(table, Tag) and "infobox" in table.get_attribute_list("class"):
            return
        trs = [c for c in ele.children if isinstance(c, Tag) and c.name == "tr"]
        header_trs: list[Tag] = []
        target_tr: Tag | None = None
        seen_th = False

        for tr in trs:
            cells = [
                c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]
            if not cells:
                continue
            all_th = all(c.name == "th" for c in cells)
            # Sidebar section headings are content labels, not part of the
            # merged header row (e.g. "Classical coupling" must not fuse
            # with the sidebar title).
            is_sidebar_heading = any(
                isinstance(c, Tag)
                and c.name in _TD_OR_TH
                and "sidebar-heading" in c.get_attribute_list("class")
                for c in cells
            )
            if is_sidebar_heading:
                break
            if all_th:
                header_trs.append(tr)
                target_tr = tr
                seen_th = True
            elif not seen_th:
                header_trs.append(tr)
            else:
                break

        # Wrap sidebar-title-with-pretitle cell content in <big> element.
        if target_tr is not None:
            for target_cell in target_tr.children:
                if (
                    isinstance(target_cell, Tag)
                    and target_cell.name in _TD_OR_TH
                    and "sidebar-title-with-pretitle"
                    in target_cell.get_attribute_list("class")
                ):
                    children = list(target_cell.children)
                    big_tag = soup.new_tag("big")
                    for child in children:
                        big_tag.append(child.extract())
                    target_cell.append(big_tag)

        if target_tr is None or len(header_trs) <= 1:
            return

        for tr in header_trs:
            if tr is target_tr:
                continue
            extra_cells = [
                c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]
            target_cells = [
                c
                for c in target_tr.children
                if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]

            for i, extra_cell in enumerate(extra_cells):
                if i < len(target_cells):
                    target_cell = target_cells[i]
                    children = list(extra_cell.children)
                    if children:
                        br = soup.new_tag("br")
                        target_cell.insert(0, br)
                        for child in reversed(children):
                            target_cell.insert(0, child.extract())
                    elif target_cell.get_text(strip=True):
                        target_cell.insert(0, soup.new_tag("br"))

            tr.decompose()

    @classmethod
    def _transform_sidebar_rows(cls, ele: Tag, soup: Tag) -> None:
        """Apply Classical-mechanics sidebar formatting to a table in place.

        Wraps specific sidebar cells in ``<b>``/``<i>`` so the Markdown output
        matches the ``cm-sidebar`` template: the title (already wrapped in
        ``<big>`` by ``_merge_header_rows``) becomes ``<b><big>…</big></b>``,
        heading/list-title/below cells get per-item ``<b>`` wrapping, and the
        caption becomes ``<i>…</i>``.
        """
        table = ele.find_parent("table")
        table_classes = (
            set(table.get_attribute_list("class")) if isinstance(table, Tag) else set()
        )
        if not table_classes & _SIDEBAR_SPEC.trigger_classes:
            return

        for cell in ele.find_all(_TD_OR_TH):
            cell_classes = set(cell.get_attribute_list("class"))
            if "sidebar-title-with-pretitle" in cell_classes:
                # _merge_header_rows already wrapped the title link in <big>;
                # bold only that <big>, leaving "Part of a series on" + <br/> outside.
                big = cell.find("big")
                if isinstance(big, Tag):
                    bold = soup.new_tag("b")
                    big.insert_after(bold)
                    bold.append(big.extract())
            else:
                for rule in _SIDEBAR_SPEC.wrap_rules:
                    if rule.css_class in cell_classes:
                        if rule.scope == "li":
                            for li in cell.find_all("li"):
                                cls._wrap_children(li, soup, rule.wrap_tag)
                        elif rule.scope == "children":
                            cls._wrap_children(cell, soup, rule.wrap_tag)
                        break

        # Section labels (Branches, Fundamentals, …) live in <div> elements
        # nested inside <td class="sidebar-content">, not in <th>/<td> cells.
        # Handle wrap rules whose scope targets descendants rather than cells.
        for rule in _SIDEBAR_SPEC.wrap_rules:
            if rule.scope == "children":
                for div in ele.find_all("div", class_=rule.css_class):
                    cls._wrap_children(div, soup, rule.wrap_tag)

        if isinstance(table, Tag):
            for caption in table.find_all("div", class_=_SIDEBAR_SPEC.caption_class):
                cls._wrap_children(caption, soup, _SIDEBAR_SPEC.caption_tag)

    @staticmethod
    def _wrap_children(target: Tag, soup: Tag, tag_name: str) -> None:
        """Move all children of ``target`` into a new ``<tag_name>`` wrapper."""
        children = list(target.children)
        wrapper = soup.new_tag(tag_name)
        for child in children:
            wrapper.append(child.extract())
        target.append(wrapper)

    @classmethod
    def _ensure_th_less_header_row(cls, ele: Tag, soup: Tag) -> None:
        """Give a ``<th>``-less table an empty ``<th>`` header row.

        A Markdown table needs a header row: ``handle_tr`` emits the GFM
        separator only for an all-``<th>`` row, and
        ``_insert_mixed_alignment_rows`` only adds a marker row to tables
        that contain at least one ``<th>``.  Wikipedia maintenance boxes
        (``ambox``) are ``<td>``-only tables, so without this they render as
        a bare ``| … | … |`` line that is not a table at all.

        Mirrors ``handle_standalone_numblk``, which prepends an empty
        ``<th>`` header row so the equation/number body row aligns like a
        numblk table.  The empty row is inserted into *ele* (the container
        being converted) so it is never added to a sibling container whose
        rows have already been dispatched, and short rows are padded to the
        widest row so the synthesized table is never ragged.
        """
        table = ele if ele.name == "table" else ele.find_parent("table")
        if not isinstance(table, Tag):
            return
        rows = cls._table_rows(table)
        if any(
            isinstance(cell, Tag) and cell.name == "th"
            for row in rows
            for cell in row.children
        ):
            return
        data_rows = [
            row
            for row in ele.find_all("tr", recursive=False)
            if any(isinstance(c, Tag) and c.name in _TD_OR_TH for c in row.children)
        ]
        if not data_rows:
            return
        widths = [
            sum(1 for c in row.children if isinstance(c, Tag) and c.name in _TD_OR_TH)
            for row in data_rows
        ]
        ncols = max(widths)
        for row, width in zip(data_rows, widths, strict=True):
            for _ in range(ncols - width):
                filler = soup.new_tag("td", attrs={"data-filler-cell": "true"})
                filler.string = "\u200b"
                row.append(filler)
        header_row = soup.new_tag("tr")
        for _ in range(ncols):
            header_row.append(soup.new_tag("th"))
        data_rows[0].insert_before(header_row)

    @classmethod
    def _insert_mixed_alignment_rows(cls, ele: Tag, soup: Tag) -> None:
        """Insert alignment marker rows for mixed ``<th>``/``<td>`` tables."""
        table_ele = ele if ele.name == "table" else ele.find_parent("table")
        is_infobox = isinstance(
            table_ele, Tag
        ) and "infobox" in table_ele.get_attribute_list("class")
        for tr in ele.find_all("tr", recursive=False):
            cells = [
                c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH
            ]
            if not cells:
                continue
            if not any(c.name == "th" for c in cells):
                continue

            # All-<th> rows are handled by suffix in _handle_tr.
            # Stop here: subsequent mixed rows should NOT get alignment
            # markers to avoid polluting tables with multiple separator
            # sections (e.g. navboxes, authority-control tables).
            # Infobox group dividers are section labels, not headers: they
            # must not terminate the scan before it reaches the first mixed
            # row, or the caption header row loses its separator.
            if all(c.name == "th" for c in cells):
                if is_infobox and cls._is_infobox_divider_row(tr):
                    continue
                break

            # Mixed row: compute alignments from content cells (majority
            # rule), then override with explicit <th> alignment only for
            # columns that have zero <td> cells.
            table_ele = tr.find_parent("table")
            alignments, cols_with_data = (
                cls._td_cell_alignments(table_ele) if table_ele else ([], set())
            )
            for i, c in enumerate(cells):
                if isinstance(c, Tag) and c.name == "th":
                    header_align = cls._cell_alignment(c)
                    if header_align != "---" and i not in cols_with_data:
                        while len(alignments) <= i:
                            alignments.append("---")
                        alignments[i] = header_align
            # Ensure at least as many alignments as cells.
            while len(alignments) < len(cells):
                alignments.append("---")
            # Right-align the scope=row label column, mirroring the
            # all-<th> header path in _handle_tr.
            has_scope_row = (
                table_ele is not None and table_ele.find("th", scope="row") is not None
            )
            if has_scope_row and alignments:
                alignments[0] = "--:"
            marker_tag = soup.new_tag("tr", attrs={"data-alignment-row": "true"})
            for a in alignments:
                td = soup.new_tag("td", attrs={"data-align": a})
                marker_tag.append(td)

            # Case 2: a leading caption row (marked with data-caption-row)
            # precedes the header row → insert the alignment marker
            # immediately AFTER the title caption row.  Infoboxes emit a
            # title caption row (data-caption-title) followed by an optional
            # image/caption row; the separator must sit between the title
            # and the following caption/header row, not after the whole
            # caption run.
            prev_tr = tr.find_previous_sibling("tr")
            if (
                is_infobox
                and prev_tr is not None
                and cls._is_infobox_divider_row(prev_tr)
            ):
                # Step over the group divider between the caption run and
                # the first mixed row so the caption-row check below fires.
                prev_tr = prev_tr.find_previous_sibling("tr")
            if prev_tr is not None and prev_tr.get("data-caption-row") == "true":
                title_tr = prev_tr
                while (
                    prev_caption := title_tr.find_previous_sibling("tr")
                ) is not None and prev_caption.get("data-caption-row") == "true":
                    title_tr = prev_caption
                title_tr.insert_after(marker_tag)
                # Only process the first mixed row; subsequent rows are not
                # alignment-related and should not get markers.
                break

            # Case 2.5: single-row mixed table (no all-<th> header row, no
            # caption) — synthesize an empty all-<td> header row so the
            # label/value row renders as a data row and the marker has a
            # row to follow. All-<td> (not <th>) avoids the all-<th>
            # alignment suffix in _handle_tr.
            cell_rows = [
                row
                for row in cls._table_rows(table_ele)
                if row.get("data-caption-row") != "true"
                and any(
                    isinstance(c, Tag) and c.name in _TD_OR_TH for c in row.children
                )
            ]
            if len(cell_rows) == 1:
                header_row = soup.new_tag("tr")
                for _ in cells:
                    header_row.append(soup.new_tag("td"))
                tr.insert_before(header_row)
                tr.insert_before(marker_tag)
                break

            # Case 3: no caption → insert AFTER header row.
            tr.insert_after(marker_tag)
            # Only process the first mixed row; subsequent rows are not
            # alignment-related and should not get markers.
            break

    @classmethod
    def _is_infobox_divider_row(cls, tr: Tag) -> bool:
        """Return whether ``tr`` is an ``infobox-header`` group-divider row.

        After ``_normalize_table_cells`` expands ``colspan``, a divider is
        an all-``<th>`` row whose cells all carry ``infobox-header``.
        """
        cells = [c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH]
        return bool(cells) and all(
            c.name == "th" and "infobox-header" in c.get_attribute_list("class")
            for c in cells
        )

    @classmethod
    def _flatten_nested_tables(cls, tbody: Tag, soup: Tag) -> None:
        """Replace nested ``<table>`` elements inside ``<td>``/``<th>`` with flat inline HTML.

        Unlike a plain ``get_text()`` call, this preserves child elements
        (``<a>``, ``<b>``, ``<sup>``, etc.) so that links and formatting
        survive the flattening.
        """
        for cell in tbody.find_all(_TD_OR_TH):
            # Process in reverse so inner tables are flattened before outer ones.
            for nested_table in reversed(list(cell.find_all("table"))):
                nodes: list[PageElement] = []
                for i, tr in enumerate(cls._table_rows(nested_table)):
                    if i > 0:
                        nodes.append(soup.new_tag("br"))
                        nodes.append(soup.new_tag("br"))
                    sub_cells = tr.find_all(_TD_OR_TH, recursive=False)
                    for j, sub_cell in enumerate(sub_cells):
                        if j > 0:
                            nodes.append(soup.new_tag("br"))
                        # Wrap <th> children in <b> to preserve navbox-group bold.
                        if sub_cell.name == "th":
                            b_tag = soup.new_tag("b")
                            for child in list(sub_cell.children):
                                b_tag.append(child)
                            nodes.append(b_tag)
                        # Wrap CSS-bold <td> children in <b> to preserve bold.
                        elif sub_cell.name == "td" and _BOLD_FONT_STYLE_REGEX.search(
                            str(sub_cell.get("style", ""))
                        ):
                            b_tag = soup.new_tag("b")
                            for child in list(sub_cell.children):
                                b_tag.append(child)
                            nodes.append(b_tag)
                        else:
                            for child in list(sub_cell.children):
                                nodes.append(child)
                for node in nodes:
                    nested_table.insert_before(node)
                nested_table.extract()

    # -- Static helpers --

    @staticmethod
    def _cell_alignment(cell: Tag) -> str:
        """Derive a GFM alignment marker from ``text-align`` in the CSS cascade.

        Checks the cell's own style, then its parent ``<tr>``, then the
        enclosing ``<table>`` — the precedence a browser applies, so tables
        like Wikipedia's ``{{Isotope sequence}}`` (row-level
        ``text-align: center``, width-only cells) keep their centering.
        Alignment declared by a blockquote widget is copied down onto its
        content table by ``_propagate_text_align`` before rendering.
        Alignments declared above that widget are page styling and are not
        followed.

        Returns one of:

        - ``"---"`` — no ``text-align`` style found (renderer default,
          typically left).  This is *not* the same as explicit
          left-alignment.
        - ``":--"`` — explicit ``text-align: left``.
        - ``"--:"`` — explicit ``text-align: right``.
        - ``":-:"`` — explicit ``text-align: center``.
        """
        row = cell.parent
        table = row.find_parent("table") if isinstance(row, Tag) else None
        for element in (cell, row, table):
            if not isinstance(element, Tag):
                continue
            if ta_match := _TEXT_ALIGN_REGEX.search(str(element.get("style", ""))):
                ta = ta_match[1]
                if ta == "center":
                    return ":-:"
                elif ta == "right":
                    return "--:"
                return ":--"
        return "---"

    @staticmethod
    def _table_rows(table: Tag | None) -> list[Tag]:
        """Collect all ``<tr>`` rows in *table*, direct or inside containers.

        Looks at direct ``<tr>`` children first; if there are none, extends
        from ``<tbody>``/``<thead>``/``<tfoot>`` containers.
        """
        if table is None:
            return []
        rows: list[Tag] = table.find_all("tr", recursive=False)
        if not rows:
            for container in table.find_all(
                ("tbody", "thead", "tfoot"), recursive=False
            ):
                rows.extend(container.find_all("tr", recursive=False))
        return rows

    @classmethod
    def _td_cell_alignments(cls, table: Tag) -> tuple[list[str], set[int]]:
        """Compute per-column GFM alignment markers from ``<td>`` cells.

        Scans all ``<tr>`` rows in *table*, collects every ``<td>`` cell,
        and for each column determines the majority alignment via
        ``_cell_alignment``.  Ties default to ``"---"`` (no explicit
        alignment).

        Returns ``(markers, cols_with_data)`` where *markers* has one
        element per column and *cols_with_data* is the set of column
        indices that contained at least one ``<td>`` cell.  Returns
        ``([], set())`` if the table has no ``<td>`` cells.
        """
        col_counts: list[dict[str, int]] = []
        cols_with_data: set[int] = set()

        # Collect alignment counts per column from all <td> cells.
        rows = cls._table_rows(table)
        for tr in rows:
            if tr.get("data-caption-row") == "true":
                continue
            col_idx = 0
            for child in tr.children:
                if not isinstance(child, Tag) or child.name not in _TD_OR_TH:
                    continue
                if child.name == "td":
                    if child.get("data-filler-cell") == "true":
                        col_idx += 1
                        continue
                    cols_with_data.add(col_idx)
                    marker = cls._cell_alignment(child)
                    while len(col_counts) <= col_idx:
                        col_counts.append({})
                    col_counts[col_idx][marker] = col_counts[col_idx].get(marker, 0) + 1
                col_idx += 1

        if not col_counts:
            return [], set()

        # Majority rule per column.
        result: list[str] = []
        for counts in col_counts:
            if not counts:
                result.append("---")
                continue
            majority = max(counts, key=lambda m: (counts[m], m))
            result.append(majority)
        return result, cols_with_data

    @staticmethod
    def _filter_table_cells(
        strings: str,
        *,
        total_colspan: int,
    ) -> str:
        """Filter, pad, and clean table cell strings for ``_handle_tr``.

        Splits the joined cell string on ``" | "``, pads to
        *total_colspan* by appending empty cells, and re-joins.  Empty
        cells are preserved so that column positions match the original
        HTML structure.

        .. note::

           If a cell contains the literal separator ``" | "`` (e.g. in
           inline code or math), the split creates a spurious extra
           cell.  This is a pre-existing limitation inherited from the
           pipe-table format; keep cell content free of bare ``" | "``
           substrings.
        """
        cells = [s.strip() for s in strings.split(" | ")]
        while len(cells) < total_colspan:
            cells.append("")
        result = " | ".join(cells)
        return result

    @staticmethod
    def process_table_cell(strings: str) -> str:
        """Process content of a table cell.

        Strips whitespace, collapses newlines, replaces leading
        whitespace with non-breaking spaces, normalizes pipe characters,
        and converts remaining newlines to ``<br/>`` tags.
        """
        leading_break = strings.startswith("\n")
        strings = strings.strip()
        strings = _CONSECUTIVE_NEWLINES_REGEX.sub("\n\n", strings)
        strings = _CONSECUTIVE_LEADING_WHITESPACES_REGEX.sub(
            lambda match: match[0].replace(" ", "&nbsp;").replace("\t", "&emsp;"),
            strings,
        )
        strings = strings.replace("\xa0", " ")
        strings = strings.replace("| |", "|")
        strings = strings.replace("| __", "|__").replace("__ |", "__ <p> ")
        strings = strings.replace("|\n|", " <p> ")
        # Remove leading and trailing ``|`` per line to prevent confusion
        # with pipe table delimiters.
        lines = strings.split("\n")
        for i, line in enumerate(lines):
            sline = line.lstrip()
            if sline.startswith("|"):
                lines[i] = line[: len(line) - len(sline)] + sline[1:]
        strings = "\n".join(lines)
        lines = strings.split("\n")
        for i, line in enumerate(lines):
            rline = line.rstrip()
            if rline.endswith("|"):
                lines[i] = rline[:-1] + line[len(rline) :]
        strings = "\n".join(lines)
        strings = _replace_pipes_outside_math(strings)
        strings = strings.strip()
        strings = strings.replace("\n\n", " <br/> <br/> ")
        strings = strings.replace("\n", " <br/> ")
        strings = strings.strip()
        if leading_break:
            strings = f" <br/> {strings}" if strings else "<br/>"
        return strings

    # -- Equation-box handling --

    @classmethod
    def handle_equation_box(
        cls,
        ele: Tag,
        soup: Tag,
        names_map: Mapping[str, str] | None = None,
    ) -> _HandlerConfig | None:
        """Handle a ``div.equation-box`` by converting it to a table.

        Extracts the title, integrates the numblk table (if present),
        and replaces the div's children with a new ``<table>`` that the
        converter renders as a Markdown table.

        Returns ``None`` after mutating *ele* in place (the converter
        dispatches the replacement table normally).
        """
        numblk = ele.find("table", class_="numblk")
        title = _equation_box_title(ele, has_numblk=numblk is not None)

        # No title and no numbering: nothing to table-ify -> plain block.
        if not title and numblk is None:
            return _HandlerConfig()

        # The box's declared alignment, inherited by all its cells.
        align = ""
        if m := _TEXT_ALIGN_REGEX.search(str(ele.get("style", ""))):
            align = m[1]

        # Remove spacer columns (width=0px <td>) from numblk rows.
        if numblk is not None:
            for tdh in tuple(numblk.find_all(_TD_OR_TH)):
                style = str(tdh.get("style", ""))
                if re.search(r"width\s*:\s*0", style, re.IGNORECASE):
                    tdh.decompose()

        # Build a new table whose cells carry the box's alignment; the
        # TableConverter derives alignment markers from these cells.
        new_table = soup.new_tag("table")
        tbody = soup.new_tag("tbody")
        new_table.append(tbody)

        # Header row: title in <th>; equation-number <th> only when a
        # numblk table (numbering) is present.
        header_row = soup.new_tag("tr")
        th1 = soup.new_tag("th")
        if align:
            _set_text_align(th1, align)
        # ``title`` is the list of leading inline nodes (e.g. ``<b>`` plus a
        # trailing parenthetical text run).  Append each so inline formatting
        # and the parenthetical are preserved in the header cell.
        for _title_node in title:
            th1.append(_title_node)
        header_row.append(th1)
        if numblk is not None:
            th2 = soup.new_tag("th")
            if align:
                _set_text_align(th2, align)
            header_row.append(th2)
        tbody.append(header_row)

        if numblk is not None:
            # Append cleaned numblk rows, propagating the box's alignment
            # onto cells that do not declare their own.
            for tr in numblk.find_all("tr"):
                new_tr = copy(tr)
                if align:
                    for cell in new_tr.find_all(_TD_OR_TH):
                        _set_text_align(cell, align)
                # The equation-number cell is the last cell. Wikipedia bolds
                # it *and* its inner reference span; drop the redundant
                # cell-level bold so the number renders as a single
                # ``__N__`` rather than ``____N____``.
                if cells := tuple(new_tr.find_all(_TD_OR_TH)):
                    _strip_cell_bold(cells[-1])
                    # Rewrite the equation-number cell to produce
                    # ``__\([N](#math%20N)\)__``: bold, fragment-only link,
                    # wrapped in escaped parentheses.
                    _rewrite_equation_number_cell(cells[-1])
                tbody.append(new_tr)
        else:
            # No numblk table: place the remaining content in a single
            # body cell (no empty equation-number column).
            body_row = soup.new_tag("tr")
            body_cell = soup.new_tag("td")
            if align:
                _set_text_align(body_cell, align)
            for child in list(ele.children):
                body_cell.append(copy(child))
            body_row.append(body_cell)
            tbody.append(body_row)

        # Replace div children with the new table.
        ele.clear()
        ele.append(new_table)

        return None

    @classmethod
    def handle_standalone_numblk(
        cls,
        ele: Tag,
        soup: Tag,
        names_map: Mapping[str, str] | None = None,
    ) -> _HandlerConfig | None:
        """Handle a standalone ``<table class="numblk">`` outside an equation-box.

        Builds a two-column equation table: an empty header row plus an
        alignment marker row, so its equation/number body row aligns like
        a numblk nested inside an equation-box div.
        """
        align = ""
        box = ele.find_previous("div", class_="equation-box")
        if isinstance(box, Tag) and (
            m := _TEXT_ALIGN_REGEX.search(str(box.get("style", "")))
        ):
            align = m[1]

        # Drop empty spacer cells (no text and no explicit width:0px style).
        for tdh in tuple(ele.find_all(_TD_OR_TH)):
            if not tdh.get_text(strip=True) and not re.search(
                r"width\s*:\s*0", str(tdh.get("style", "")), re.IGNORECASE
            ):
                tdh.decompose()

        tbody = ele.find("tbody") or ele
        header_row = soup.new_tag("tr")
        th1 = soup.new_tag("th")
        th2 = soup.new_tag("th")
        if align:
            _set_text_align(th1, align)
            _set_text_align(th2, align)
        header_row.append(th1)
        header_row.append(th2)
        tbody.insert(0, header_row)

        if align:
            for tr in tbody.find_all("tr"):
                if tr is header_row:
                    continue
                for cell in tr.find_all(_TD_OR_TH):
                    _set_text_align(cell, align)
        # Rewrite equation-number cells regardless of alignment,
        # prepending an <a id> anchor derived from the originating
        # table id so prose links like #math%20N resolve correctly.
        # The cell-level bold is dropped unconditionally here too: the anchor
        # is prepended ahead of the number, and an inherited
        # ``font-weight: bold`` would otherwise wrap the anchor in the emitted
        # ``__...__`` (mirrors the equation-box path).
        default_origin = str(ele.get("id", "")) if ele.get("id") else None
        for tr in tbody.find_all("tr"):
            if tr is header_row:
                continue
            if cells := tuple(tr.find_all(_TD_OR_TH)):
                _strip_cell_bold(cells[-1])
                raw = tr.get("data-origin-id")
                origin = str(raw) if raw else default_origin
                anchor = origin.replace("_", " ") if origin else None
                _rewrite_equation_number_cell(cells[-1], anchor_id=anchor)

        return cls.handle_table(ele, frozenset(), soup)


TableConverter._BlockquoteShape = _BlockquoteShape

"""Exported names from this module."""
__all__ = ()
