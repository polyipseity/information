"""DOM vocabulary and row/cell predicates shared by the table modules.

``_TD_OR_TH`` and ``_BOLD_FONT_STYLE_REGEX`` describe how Wikipedia marks a
table cell, and ``_cell_children``/``_single_cell``/``_table_rows`` walk the
``<tr>`` and ``<table>`` shapes.  Every table module reads them — the
dispatch handlers in ``table``, the alignment, blockquote, equation-box and
normalization layers, and the handler code in ``converter`` — so they live
below all of them instead of inside the dispatch class.  ``table_markdown``
is the one table module that reads none of them: it works on rendered
strings, not on the tree.
"""

import re

from bs4 import Tag

"""Exported names from this module."""
__all__ = ()

"""Table cell tag names."""
_TD_OR_TH = frozenset({"td", "th"})
"""Bold font-weight style detector (needed for _handle_tr)."""
_BOLD_FONT_STYLE_REGEX = re.compile(r"\bfont-weight\s*:\s*bold\b", re.IGNORECASE)


def _cell_children(tag: Tag) -> list[Tag]:
    """Return the ``<td>``/``<th>`` children of *tag*, in document order."""
    return [c for c in tag.children if isinstance(c, Tag) and c.name in _TD_OR_TH]


def _single_cell(tr: Tag) -> Tag | None:
    """Return the only ``<td>``/``<th>`` child of *tr*, or ``None``."""
    cells = _cell_children(tr)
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
