"""Table handling for Wikipedia HTML.

``TableConverter`` is a stateless class whose classmethods/staticmethods
handle HTML table conversion to Markdown (``handle_table``, ``handle_tbody``,
``handle_standalone_numblk``, etc.).  Extracted from ``WikiHtmlConverter``.

Most methods are pure dispatch handlers (they return a ``_HandlerConfig`` and
no more).  ``handle_table`` and ``_blockquote_wrap_split`` contain conversion
logic beyond dispatch: they mutate the tree, build caption/header rows, and
render blockquote-wrapped split tables respectively.

The cell vocabulary (``_TD_OR_TH``, ``_BOLD_FONT_STYLE_REGEX``) and the
row/cell predicates (``_single_cell``, ``_table_rows``) live in
``table_dom``; the pipe-table writer (``_reformat_table`` and its row and
separator helpers) lives in ``table_markdown``; the alignment layer
(``_cell_alignment``, ``_td_cell_alignments``) lives in ``table_align``;
the blockquote widget shapes and their wrapping live in
``table_blockquote``; the equation-box layer lives in ``table_equation``;
the row/cell normalizers and the order they run in live in
``table_normalize``.  All six are called through their module.
"""

from collections.abc import Mapping
from copy import copy

from bs4 import NavigableString, Tag

from . import (
    table_align,
    table_blockquote,
    table_dom,
    table_equation,
    table_markdown,
    table_normalize,
)
from .ast_utils import _replace_pipes_outside_math
from .template_config import (
    _CONSECUTIVE_LEADING_WHITESPACES_REGEX,
    _CONSECUTIVE_NEWLINES_REGEX,
    ColumnSplit,
)
from .types import _HandlerConfig


class TableConverter:
    """Stateless table-to-Markdown conversion utilities.

    All methods are ``@classmethod`` or ``@staticmethod``.  Methods that
    modify the BeautifulSoup tree receive the ``soup`` object as an
    explicit parameter.
    """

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
            cells = table_dom._cell_children(tr)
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
        cells = table_dom._cell_children(target_tr)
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

    @classmethod
    def _blockquote_wrap(
        cls,
        s: str,
        *,
        shape: table_blockquote._BlockquoteShape,
        link_comment: str,
        title_md: str,
        section_headers: list[str],
    ) -> str:
        """Wrap rendered inner-table output in the shape's blockquote form."""
        if shape.spec.split is None:
            return table_blockquote._blockquote_wrap_table(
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
        lines = table_blockquote._blockquote_head(link_comment, title_md)
        if first_header:
            lines.extend([f"> __{first_header}__", ">"])

        header_row: list[str] = []
        data_rows: list[list[str]] = []

        for row in s.split("\n"):
            row = row.strip()
            if not row:
                continue
            cells = table_markdown._smart_split_row(row)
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
            """Format a list of cell values as a blockquoted pipe-table row."""
            return "> " + table_markdown._row([c if c else " " for c in cells])

        # Build linear/first table.
        if header_row:
            lin_cols = _pick(header_row, split.first_indices)
            sep_cells = [
                table_markdown._format_separator_cell(3, ":-:") for _ in lin_cols
            ]
            lines.append(_fmt(lin_cols))
            lines.append("> " + table_markdown._separator_row(sep_cells))
        for row_cells in data_rows:
            lines.append(_fmt(_pick(row_cells, split.first_indices)))

        if second_header:
            lines.append(">")
            lines.append(f"> __{second_header}__")
            lines.append(">")

        # Build angular/second table.
        if header_row:
            ang_cols = _pick(header_row, split.second_indices)
            sep_cells = [
                table_markdown._format_separator_cell(3, ":-:") for _ in ang_cols
            ]
            lines.append(_fmt(ang_cols))
            lines.append("> " + table_markdown._separator_row(sep_cells))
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

        The tree mutations run in ``table_normalize._TBODY_NORMALIZE_STEPS``
        order, which the module owns as data.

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
        shape = table_blockquote._blockquote_table_shape(ele)
        if shape is not None:
            inner_table = shape.inner_table
            container = ele.find_parent("table")
            if container is not None:
                table_blockquote._propagate_text_align(inner_table, container)
            inner_table.extract()
            section_headers = table_blockquote._extract_section_headers(inner_table)
            table_blockquote._promote_first_row_to_header(inner_table)
            ele.append(inner_table)
            for tr in ele.find_all("tr", recursive=False):
                tr.extract()
            title_md, link_comment = table_blockquote._extract_blockquote_header(
                shape, names_map=names_map
            )
            table_normalize._flatten_nested_tables(ele, soup)
            table_normalize._normalize_table_cells(ele, soup)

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
        for _label, step in table_normalize._TBODY_NORMALIZE_STEPS:
            step(ele, soup)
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
        table_normalize._normalize_table_cells(ele, soup)
        table_normalize._merge_header_rows(ele, soup)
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
        # Table row shape comes from table_markdown's single definition; see
        # the ownership note on _HandlerConfig in types.py.
        joiner = table_markdown._ROW_JOINER
        prefix = table_markdown._ROW_PREFIX
        suffix = table_markdown._ROW_SUFFIX + "\n"

        for child in list(ele.children):
            if isinstance(child, NavigableString) and not child.strip():
                child.extract()

        tag_cells = table_dom._cell_children(ele)

        total_colspan = sum(int(str(c.get("colspan", "1"))) for c in tag_cells)

        # Check for alignment marker row (from
        # table_normalize._insert_mixed_alignment_rows).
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
                process_strings=lambda _: table_markdown._separator_row(markers) + "\n",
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
                table_align._td_cell_alignments(table) if table else ([], set())
            )
            for i, child in enumerate(tag_cells):
                header_align = table_align._cell_alignment(child)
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
            suffix += table_markdown._separator_row(alignments) + "\n"
        else:
            for child in ele.children:
                if isinstance(child, Tag) and child.name == "th":
                    if not table_dom._BOLD_FONT_STYLE_REGEX.search(
                        str(child.get("style", ""))
                    ):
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

    # -- Static helpers --

    @staticmethod
    def _filter_table_cells(
        strings: str,
        *,
        total_colspan: int,
    ) -> str:
        """Filter, pad, and clean table cell strings for ``_handle_tr``.

        Splits the joined cell string on the shared row joiner
        (``table_markdown._ROW_JOINER``), pads to *total_colspan* by
        appending empty cells, and re-joins.  Empty cells are preserved so
        that column positions match the original HTML structure.

        .. note::

           If a cell contains the literal separator ``" | "`` (e.g. in
           inline code or math), the split creates a spurious extra
           cell.  This is a pre-existing limitation inherited from the
           pipe-table format; keep cell content free of bare ``" | "``
           substrings.
        """
        cells = [s.strip() for s in strings.split(table_markdown._ROW_JOINER)]
        while len(cells) < total_colspan:
            cells.append("")
        result = table_markdown._ROW_JOINER.join(cells)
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
    def handle_standalone_numblk(
        cls,
        ele: Tag,
        soup: Tag,
        names_map: Mapping[str, str] | None = None,
    ) -> _HandlerConfig | None:
        """Handle a standalone ``<table class="numblk">`` outside an equation-box.

        The two-column equation table, with its empty header row and its
        rewritten number cells, is built by
        ``table_equation._prepare_standalone_numblk``.  The caption hand-off
        stays here because it is ``handle_table``'s job.
        """
        table_equation._prepare_standalone_numblk(ele, soup)
        return cls.handle_table(ele, frozenset(), soup)


"""Exported names from this module."""
__all__ = ()
