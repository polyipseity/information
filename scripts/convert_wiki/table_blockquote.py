"""Blockquote table shapes: matching a widget table and emitting a blockquote.

Wikipedia wraps small navigational tables (navboxes, sidebars) in an outer
table whose rows hold the title, the v/t/e navbar, and the content.  A shape
from ``template_config._TABLE_BLOCKQUOTE_SPECS`` names the trigger classes and
the cells to read; ``_blockquote_table_shape`` matches a ``<tbody>`` against
it, ``_extract_blockquote_header`` renders the title and navbar links, and
``_blockquote_wrap_table`` prefixes the rendered Markdown with a blockquote.
The dispatch class keeps the two wrappers that split a layout into two tables
and hands the rest to this module.
"""

import re
import urllib.parse
from collections.abc import Mapping
from dataclasses import dataclass

from bs4 import NavigableString, Tag

from . import config as _cfg
from . import table_align, table_dom
from .template_config import (
    _TABLE_BLOCKQUOTE_SPECS,
    CellSelector,
    TableBlockquoteSpec,
)
from .utils import (
    _fix_name_maybe,
    _markdown_link_target,
    _plain_fragment,
)

"""Exported names from this module."""
__all__ = ()


@dataclass(frozen=True)
class _BlockquoteShape:
    """A matched blockquote table shape and the cells it selects."""

    spec: TableBlockquoteSpec
    title_cell: Tag
    navbar_cell: Tag
    content_cell: Tag
    inner_table: Tag


def _propagate_text_align(inner_table: Tag, container: Tag) -> None:
    """Copy the nearest declared ``text-align`` onto *inner_table*.

    ``text-align`` inherits, so a widget that centers its own text centers
    the tables it contains.  ``table_align._cell_alignment`` stops its cascade at the
    nearest ``<table>``, so the widget's declaration is copied onto that
    table instead.  The walk stops at *container*: an alignment declared
    above the matched widget is page styling and must not reach the table.
    """
    if table_align._TEXT_ALIGN_REGEX.search(str(inner_table.get("style", ""))):
        return
    for element in inner_table.parents:
        if not isinstance(element, Tag):
            continue
        if match := table_align._TEXT_ALIGN_REGEX.search(str(element.get("style", ""))):
            table_align._set_text_align(inner_table, match[1])
            return
        if element is container:
            return


def _select_cell(trs: list[Tag], selector: CellSelector) -> Tag | None:
    """Return the single cell a selector names, or ``None``."""
    if selector.row >= len(trs):
        return None
    cell = table_dom._single_cell(trs[selector.row])
    if cell is None:
        return None
    if selector.row_classes and not selector.row_classes & set(
        cell.get_attribute_list("class")
    ):
        return None
    return cell


def _substantial_inner_table(cell: Tag, min_rows: int) -> Tag | None:
    """Return the cell's first descendant table with at least *min_rows*."""
    for inner in cell.find_all("table"):
        if len(table_dom._table_rows(inner)) >= min_rows:
            return inner
    return None


def _blockquote_table_shape(tbody: Tag) -> _BlockquoteShape | None:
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
        title_cell = _select_cell(trs, spec.title)
        navbar_cell = _select_cell(trs, spec.navbar)
        content_cell = _select_cell(trs, spec.content)
        if title_cell is None or navbar_cell is None or content_cell is None:
            continue
        inner_table = _substantial_inner_table(content_cell, spec.min_inner_table_rows)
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


def _www_href_parts(href: str) -> tuple[str, str]:
    """Split a Wikipedia link href into ``(page_title, fragment)``."""
    for prefix in (f"{_cfg._WIKI_HOST_URL}/wiki/", "/wiki/"):
        if href.startswith(prefix):
            href = href[len(prefix) :]
            break
    page, _, fragment = href.partition("#")
    page = urllib.parse.unquote(page).replace("_", " ")
    return page, _plain_fragment(fragment) if fragment else ""


def _title_link_markdown(
    anchor: Tag, *, names_map: Mapping[str, str] | None = None
) -> str:
    """Render one anchor as the relative Markdown link the pipeline uses."""
    page, fragment = _www_href_parts(str(anchor.get("href", "")))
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


def _inline_links_markdown(
    element: Tag, *, names_map: Mapping[str, str] | None = None
) -> str:
    """Render an element's text and anchors as one Markdown line."""
    parts: list[str] = []
    for child in element.children:
        if isinstance(child, NavigableString):
            text = child.strip()
            if text:
                parts.append(text)
        elif isinstance(child, Tag) and child.name == "a":
            parts.append(_title_link_markdown(child, names_map=names_map))
    return " ".join(parts)


def _link_comment(cell: Tag | None) -> str:
    """Build the v/t/e link comment from a cell's anchors."""
    if cell is None:
        return ""
    parts = [f"- [{a.get_text()}]({a.get('href', '')})" for a in cell.find_all("a")]
    return f"<!-- {' '.join(parts)} -->" if parts else ""


def _style_contains(style: str, needles: tuple[str, ...]) -> bool:
    """Return whether every needle appears in a style attribute."""
    return all(needle in style for needle in needles)


def _blockquote_title_md(
    shape: _BlockquoteShape, *, names_map: Mapping[str, str] | None
) -> str:
    """Read a shape's title using the strategy its spec names."""
    selector = shape.spec.title
    if selector.element == "styled_div":
        for div in shape.title_cell.find_all("div"):
            if _style_contains(str(div.get("style", "")), selector.style_contains):
                return _inline_links_markdown(div, names_map=names_map)
        return re.sub(r"^vte\s*", "", shape.title_cell.get_text()).strip()
    if selector.element == "first_link":
        anchor = shape.title_cell.find("a")
        if isinstance(anchor, Tag):
            return _title_link_markdown(anchor, names_map=names_map)
    return shape.title_cell.get_text(strip=True)


def _extract_blockquote_header(
    shape: _BlockquoteShape,
    *,
    names_map: Mapping[str, str] | None = None,
) -> tuple[str, str]:
    """Return the blockquote title and the navbar link comment."""
    return (
        _blockquote_title_md(shape, names_map=names_map),
        _link_comment(shape.navbar_cell),
    )


def _blockquote_head(link_comment: str, title_md: str) -> list[str]:
    """Return the blockquote header lines for a comment and a title."""
    lines: list[str] = []
    if link_comment:
        lines.extend([f"> {link_comment}", ">"])
    if title_md:
        lines.extend([f"> __{title_md}__", ">"])
    return lines


def _blockquote_wrap_table(s: str, *, link_comment: str, title_md: str) -> str:
    """Wrap a rendered Markdown table in a blockquote with its header.

    The table's own separator row is kept as rendered; alignment is
    derived before this point and padding happens afterwards in
    ``table_markdown._reformat_blockquoted_tables``.
    """
    body = [f"> {line}" if line.strip() else ">" for line in s.strip().split("\n")]
    return "\n".join([*_blockquote_head(link_comment, title_md), *body])


def _promote_first_row_to_header(table: Tag) -> None:
    """Turn a ``<td>``-only first row into a ``<th>`` header row.

    The row labels the table's columns.  Without this the rendered
    Markdown table starts with the empty header row that
    ``table_normalize._ensure_th_less_header_row`` synthesizes for a
    ``<th>``-less table.
    Cell styles are untouched, so alignment derivation is unchanged.
    """
    rows = table_dom._table_rows(table)
    if not rows:
        return
    cells = [
        c
        for c in rows[0].children
        if isinstance(c, Tag) and c.name in table_dom._TD_OR_TH
    ]
    if not cells or any(cell.name == "th" for cell in cells):
        return
    for cell in cells:
        cell.name = "th"


def _extract_section_headers(inner_table: Tag) -> list[str]:
    """Remove and return the bold multi-column labels of a split layout.

    A split layout labels its column groups with bold ``<td>`` cells that
    span the group, so the span is what distinguishes a label from an
    ordinary bold cell.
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
        and table_dom._BOLD_FONT_STYLE_REGEX.search(str(cell.get("style", "")))
        and str(cell.get("colspan", "1")).isdigit()
        and int(str(cell.get("colspan", "1"))) > 1
    ]
    headers = [cell.get_text(strip=True) for cell in bold_cells]
    for cell in bold_cells:
        cell.extract()
    return headers
