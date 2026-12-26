"""Row and cell normalization: the ``<tbody>`` mutators, in one fixed order.

``_TBODY_NORMALIZE_STEPS`` orders the passes ``TableConverter.handle_tbody``
applies before a table is rendered: flatten nested tables, rewrite infobox
caption rows, expand colspans and rowspans into filler cells, bold infobox
dividers, synthesize a header row for ``<th>``-less tables, merge header
rows, format sidebar rows, and insert mixed-row alignment markers.  The
order is the contract, so it lives in the tuple rather than in the order of
statements on the handler.
"""

import re
from collections.abc import Callable
from copy import copy

from bs4 import PageElement, Tag

from . import table_align, table_dom
from .template_config import _INFOBOX_CAPTION_RULES, _SIDEBAR_SPEC

"""Exported names from this module."""
__all__ = ()


def _flatten_nested_tables(tbody: Tag, soup: Tag) -> None:
    """Replace nested ``<table>`` elements inside ``<td>``/``<th>`` with flat inline HTML.

    Unlike a plain ``get_text()`` call, this preserves child elements
    (``<a>``, ``<b>``, ``<sup>``, etc.) so that links and formatting
    survive the flattening.
    """
    for cell in tbody.find_all(table_dom._TD_OR_TH):
        # Process in reverse so inner tables are flattened before outer ones.
        for nested_table in reversed(list(cell.find_all("table"))):
            nodes: list[PageElement] = []
            for i, tr in enumerate(table_dom._table_rows(nested_table)):
                if i > 0:
                    nodes.append(soup.new_tag("br"))
                    nodes.append(soup.new_tag("br"))
                sub_cells = tr.find_all(table_dom._TD_OR_TH, recursive=False)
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
                    elif (
                        sub_cell.name == "td"
                        and table_dom._BOLD_FONT_STYLE_REGEX.search(
                            str(sub_cell.get("style", ""))
                        )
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


def _transform_infobox_caption_rows(ele: Tag, soup: Tag) -> None:
    """Rewrite configured infobox caption rows as caption-style rows.

    A caption-role row (for example ``infobox-above`` or ``infobox-image``)
    is converted into a two-``<td>`` row: an empty zero-width-space column
    followed by the original cell's children, wrapped when the role
    declares a wrapper tag.  The new row is marked
    ``data-caption-row="true"`` so alignment detection and
    ``table_align._td_cell_alignments`` skip it, mirroring ``<caption>``
    handling in ``TableConverter.handle_table``.
    """
    for tr in tuple(ele.find_all("tr")):
        cells = table_dom._cell_children(tr)
        if len(cells) != 1:
            continue
        cell = cells[0]
        cell_classes = cell.get_attribute_list("class")

        for rule in _INFOBOX_CAPTION_RULES:
            if cell.name in table_dom._TD_OR_TH and rule.cell_class in cell_classes:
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
                if rule.wrap_tag is not None and rule.wrap_tag == "b":
                    new_tr["data-caption-title"] = "true"
                tr.replace_with(new_tr)
                break


def _normalize_table_cells(ele: Tag, soup: Tag) -> None:
    """Normalize table cell layout for consistent column count.

    Expands ``colspan`` and ``rowspan`` attributes by inserting
    duplicate or filler cells so that every row has the same number
    of visible cells.
    """
    for tdh in tuple(ele.find_all(table_dom._TD_OR_TH)):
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
                    marker = "\u200b" if navbox else ("^<" if orig_colspan > 1 else "^")
                    for _ in range(orig_colspan):
                        new_tdh = soup.new_tag("td")
                        new_tdh.string = marker
                        new_tdh["data-filler-cell"] = "true"
                        current_row.insert(col_idx, new_tdh)


def _bold_infobox_dividers(ele: Tag, soup: Tag) -> None:
    """Bold ``infobox-header`` group-divider cells.

    Group dividers (``<th class="infobox-header">``) render as ordinary
    all-``<th>`` rows, whose cells are not auto-bolded like mixed-row
    ``<th>`` cells.  Wrapping their content in ``<b>`` makes each divider
    read as a bold label row (``| __General__ | … |``) in the output.
    """
    table = ele if ele.name == "table" else ele.find_parent("table")
    if not isinstance(table, Tag) or "infobox" not in table.get_attribute_list("class"):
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


def _transform_col_begin_table(ele: Tag, soup: Tag) -> None:
    """Restructure ``col-begin`` tables so each definition-list entry is its own row.

    Wikipedia ``col-begin`` tables are two-column definition lists: a single
    ``<tr>`` whose cells each hold a ``<dl>`` of ``<dt>`` term / ``<dd>``
    description pairs (border 0, no column headers).  The pipe-table writer
    renders a table as one row per ``<tr>``, so a single-row table crams all
    entries of both cells onto one line, making the section unreadable.

    This pass restructures each ``col-begin`` table so every entry becomes its
    own row: row *i* puts entry *i* of the left cell in column 1 and entry *i*
    of the right cell in column 2 (empty cell where one side runs out).  Each
    cell keeps its ``<dl>`` with ``<dt>``/``<dd>`` so bold terms and descriptions
    survive downstream; the table gains one row per entry instead of one row
    total.
    """
    table = ele if ele.name == "table" else ele.find_parent("table")
    if not isinstance(table, Tag):
        return
    classes = table.get_attribute_list("class")
    if "col-begin" not in classes:
        return

    trs = table_dom._table_rows(table)
    if not trs:
        return

    # Collect each cell's dl entries as (dt_tag, dd_tag) pairs, preserving
    # the original tags and all their children (links, bold styles, etc.).
    # Extract the dt/dd tags from the tree BEFORE decomposing any rows, since
    # tr.decompose() would destroy their descendant dt/dd tags.
    cell_entries: list[list[tuple[Tag | None, Tag | None]]] = []
    for tr in trs:
        cells = table_dom._cell_children(tr)
        if not cells:
            continue
        for cell in cells:
            entries: list[tuple[Tag | None, Tag | None]] = []
            dl = cell.find("dl", recursive=False)
            if dl is None:
                entries.append((None, None))
            else:
                dts = dl.find_all("dt", recursive=False)
                dds = dl.find_all("dd", recursive=False)
                for dt, dd in zip(dts, dds):
                    dt.extract()
                    dd.extract()
                    entries.append((dt, dd))
            cell_entries.append(entries)

    if not cell_entries:
        return

    n_rows = max(len(entries) for entries in cell_entries)

    # Remove all existing rows and rebuild: row i pairs entry i of each cell.
    # Original dt/dd tags are moved (already extracted) so links/styles survive.
    for tr in list(trs):
        tr.decompose()

    for i in range(n_rows):
        new_tr = soup.new_tag("tr")
        for entries in cell_entries:
            new_cell = soup.new_tag("td")
            if i < len(entries):
                dt_tag, dd_tag = entries[i]
                if dt_tag is not None and dd_tag is not None:
                    dl = soup.new_tag("dl")
                    dl.append(dt_tag)
                    dl.append(dd_tag)
                    new_cell.append(dl)
            new_tr.append(new_cell)
        table.append(new_tr)


def _ensure_th_less_header_row(ele: Tag, soup: Tag) -> None:
    """Give a ``<th>``-less table an empty ``<th>`` header row.

    A Markdown table needs a header row: ``TableConverter.handle_tr`` emits
    the GFM separator only for an all-``<th>`` row, and
    ``_insert_mixed_alignment_rows`` only adds a marker row to tables that
    contain at least one ``<th>``.  Wikipedia maintenance boxes (``ambox``)
    are ``<td>``-only tables, so without this they render as a bare
    ``| … | … |`` line that is not a table at all.

    Mirrors ``table_equation._prepare_standalone_numblk``, which prepends
    an empty ``<th>`` header row so the equation/number body row aligns
    like a numblk table.  The empty row is inserted into *ele* (the
    container being converted) so it is never added to a sibling
    container whose rows have already been dispatched, and short rows are
    padded to the widest row so the synthesized table is never ragged.
    """
    table = ele if ele.name == "table" else ele.find_parent("table")
    if not isinstance(table, Tag):
        return
    rows = table_dom._table_rows(table)
    if any(
        isinstance(cell, Tag) and cell.name == "th"
        for row in rows
        for cell in row.children
    ):
        return
    data_rows = [
        row
        for row in ele.find_all("tr", recursive=False)
        if table_dom._cell_children(row)
    ]
    if not data_rows:
        return
    widths = [len(table_dom._cell_children(row)) for row in data_rows]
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


def _merge_header_rows(ele: Tag, soup: Tag) -> None:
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
        cells = table_dom._cell_children(tr)
        if not cells:
            continue
        all_th = all(c.name == "th" for c in cells)
        # Sidebar section headings are content labels, not part of the
        # merged header row (e.g. "Classical coupling" must not fuse
        # with the sidebar title).
        is_sidebar_heading = any(
            "sidebar-heading" in c.get_attribute_list("class") for c in cells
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
        for target_cell in table_dom._cell_children(target_tr):
            if "sidebar-title-with-pretitle" in target_cell.get_attribute_list("class"):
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
        extra_cells = table_dom._cell_children(tr)
        target_cells = table_dom._cell_children(target_tr)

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


def _transform_sidebar_rows(ele: Tag, soup: Tag) -> None:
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

    for cell in ele.find_all(table_dom._TD_OR_TH):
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
                            _wrap_children(li, soup, rule.wrap_tag)
                    elif rule.scope == "children":
                        _wrap_children(cell, soup, rule.wrap_tag)
                    break

    # Section labels (Branches, Fundamentals, …) live in <div> elements
    # nested inside <td class="sidebar-content">, not in <th>/<td> cells.
    # Handle wrap rules whose scope targets descendants rather than cells.
    for rule in _SIDEBAR_SPEC.wrap_rules:
        if rule.scope == "children":
            for div in ele.find_all("div", class_=rule.css_class):
                _wrap_children(div, soup, rule.wrap_tag)

    if isinstance(table, Tag):
        for caption in table.find_all("div", class_=_SIDEBAR_SPEC.caption_class):
            _wrap_children(caption, soup, _SIDEBAR_SPEC.caption_tag)


def _wrap_children(target: Tag, soup: Tag, tag_name: str) -> None:
    """Move all children of ``target`` into a new ``<tag_name>`` wrapper."""
    children = list(target.children)
    wrapper = soup.new_tag(tag_name)
    for child in children:
        wrapper.append(child.extract())
    target.append(wrapper)


def _insert_mixed_alignment_rows(ele: Tag, soup: Tag) -> None:
    """Insert alignment marker rows for mixed ``<th>``/``<td>`` tables."""
    table_ele = ele if ele.name == "table" else ele.find_parent("table")
    is_infobox = isinstance(
        table_ele, Tag
    ) and "infobox" in table_ele.get_attribute_list("class")
    for tr in ele.find_all("tr", recursive=False):
        cells = table_dom._cell_children(tr)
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
            if is_infobox and _is_infobox_divider_row(tr):
                continue
            break

        # Mixed row: compute alignments from content cells (majority
        # rule), then override with explicit <th> alignment only for
        # columns that have zero <td> cells.
        table_ele = tr.find_parent("table")
        alignments, cols_with_data = (
            table_align._td_cell_alignments(table_ele) if table_ele else ([], set())
        )
        for i, c in enumerate(cells):
            if isinstance(c, Tag) and c.name == "th":
                header_align = table_align._cell_alignment(c)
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
        if is_infobox and prev_tr is not None and _is_infobox_divider_row(prev_tr):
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
            for row in table_dom._table_rows(table_ele)
            if row.get("data-caption-row") != "true" and table_dom._cell_children(row)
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


def _is_infobox_divider_row(tr: Tag) -> bool:
    """Return whether ``tr`` is an ``infobox-header`` group-divider row.

    After ``_normalize_table_cells`` expands ``colspan``, a divider is
    an all-``<th>`` row whose cells all carry ``infobox-header``.
    """
    cells = table_dom._cell_children(tr)
    return bool(cells) and all(
        c.name == "th" and "infobox-header" in c.get_attribute_list("class")
        for c in cells
    )


"""Ordered (label, function) tbody normalization passes applied by ``handle_tbody``."""
_TBODY_NORMALIZE_STEPS: tuple[tuple[str, Callable[[Tag, Tag], None]], ...] = (
    ("flatten nested tables", _flatten_nested_tables),
    ("rewrite infobox caption rows", _transform_infobox_caption_rows),
    ("expand colspans and rowspans", _normalize_table_cells),
    ("bold infobox dividers", _bold_infobox_dividers),
    ("restructure col-begin tables", _transform_col_begin_table),
    ("synthesize a header row for th-less tables", _ensure_th_less_header_row),
    ("merge header rows", _merge_header_rows),
    ("format sidebar rows", _transform_sidebar_rows),
    ("insert mixed-row alignment markers", _insert_mixed_alignment_rows),
)
