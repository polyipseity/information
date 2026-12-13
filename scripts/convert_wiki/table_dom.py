"""DOM vocabulary and row/cell predicates shared by the table modules.

``_TD_OR_TH`` and ``_BOLD_FONT_STYLE_REGEX`` describe how Wikipedia marks a
table cell, and ``_single_cell``/``_table_rows`` walk ``<tr>`` rows.  The
conversion handlers and the Markdown rewriter both read them, so they live
below both instead of inside the dispatch class.
"""

import re

from bs4 import Tag

"""Exported names from this module."""
__all__ = ()

"""Table cell tag names."""
_TD_OR_TH = frozenset({"td", "th"})
"""Bold font-weight style detector (needed for _handle_tr)."""
_BOLD_FONT_STYLE_REGEX = re.compile(r"\bfont-weight\s*:\s*bold\b", re.IGNORECASE)


def _single_cell(tr: Tag) -> Tag | None:
    """Return the only ``<td>``/``<th>`` child of *tr*, or ``None``."""
    cells = [c for c in tr.children if isinstance(c, Tag) and c.name in _TD_OR_TH]
    return cells[0] if len(cells) == 1 else None


def _table_rows(table: Tag | None) -> list[Tag]:
    """Collect all ``<tr>`` rows in *table*, direct or inside containers.

    Looks at direct ``<tr>`` children first; if there are none, extends
    from ``<tbody>``/``<thead>``/``<tfoot>`` containers.
    """
    if table is None:
        return []
    rows: list[Tag] = table.find_all("tr", recursive=False)
    if not rows:
        for container in table.find_all(("tbody", "thead", "tfoot"), recursive=False):
            rows.extend(container.find_all("tr", recursive=False))
    return rows
