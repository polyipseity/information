"""Cell alignment: reading ``text-align`` and deriving GFM markers.

``_cell_alignment`` reads one cell's GFM alignment through the CSS cascade,
``_td_cell_alignments`` reduces a table's ``<td>`` cells to one marker per
column, and ``_set_text_align`` writes the declaration the equation-box and
blockquote handlers need to propagate.  The renderers read the markers and
the handlers write the styles, so the layer lives below both instead of
inside the dispatch class.
"""

import re

from bs4 import Tag

from . import table_dom

"""Exported names from this module."""
__all__ = ()

"""Text-align style extractor."""
_TEXT_ALIGN_REGEX = re.compile(
    r"\btext-align\s*:\s*(left|center|right)\b", re.IGNORECASE
)


def _set_text_align(cell: Tag, align: str) -> None:
    """Append ``text-align`` to *cell*'s style unless it already declares one.

    A trailing semicolon is inserted when *cell* already carries a style so
    the two declarations do not run together (``color: redtext-align``).
    """
    style = str(cell.get("style", "")).rstrip(";")
    if _TEXT_ALIGN_REGEX.search(style):
        return
    cell["style"] = (
        f"{style};text-align: {align};" if style else f"text-align: {align};"
    )


def _cell_alignment(cell: Tag) -> str:
    """Derive a GFM alignment marker from ``text-align`` in the CSS cascade.

    Checks the cell's own style, then its parent ``<tr>``, then the
    enclosing ``<table>`` — the precedence a browser applies, so tables
    like Wikipedia's ``{{Isotope sequence}}`` (row-level
    ``text-align: center``, width-only cells) keep their centering.
    Alignment declared by a blockquote widget is copied down onto its
    content table by ``table_blockquote._propagate_text_align`` before rendering.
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


def _td_cell_alignments(table: Tag) -> tuple[list[str], set[int]]:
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
    rows = table_dom._table_rows(table)
    for tr in rows:
        if tr.get("data-caption-row") == "true":
            continue
        col_idx = 0
        for child in table_dom._cell_children(tr):
            if child.name == "td":
                if child.get("data-filler-cell") == "true":
                    col_idx += 1
                    continue
                cols_with_data.add(col_idx)
                marker = _cell_alignment(child)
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
