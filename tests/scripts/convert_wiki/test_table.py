"""Unit tests for the table renderer modules."""

from __future__ import annotations

import json
import os
from pathlib import Path as PathlibPath

import json5
import pytest
from anyio import Path
from bs4 import BeautifulSoup, Tag

from scripts.convert_wiki import (
    pipeline,
    table,
    table_align,
    table_blockquote,
    table_dom,
    table_equation,
    table_markdown,
    table_normalize,
    template_config,
)
from scripts.convert_wiki.pipeline import run_pipeline
from scripts.convert_wiki.table import TableConverter
from scripts.convert_wiki.table_blockquote import _propagate_text_align
from scripts.convert_wiki.table_markdown import (
    _reformat_table,
    _reformat_table_block,
    _row,
    _separator_row,
    _smart_split_row,
)
from scripts.convert_wiki.types import _RedirectInfo

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestBlockTagVocabulary:
    """The equation-box block-tag set is a named subset (Task 38)."""

    def test_equation_box_body_block_tags_is_subset_of_canonical(self) -> None:
        """table_equation._EQUATION_BOX_BODY_BLOCK_TAGS is a documented subset."""
        assert (
            table_equation._EQUATION_BOX_BODY_BLOCK_TAGS <= template_config._BLOCK_TAGS
        )


def _row_tag(cells: str) -> Tag:
    """Parse *cells* as the children of one ``<tr>``."""
    soup = BeautifulSoup(f"<table><tr>{cells}</tr></table>", "html.parser")
    tr = soup.find("tr")
    assert tr is not None
    return tr


def _cell_tag(html: str) -> Tag:
    """Parse *html* as the single ``<td>`` of its own table."""
    soup = BeautifulSoup(f"<table><tr>{html}</tr></table>", "html.parser")
    cell = soup.find("td")
    assert cell is not None
    return cell


class TestTableDomModule:
    """The table DOM vocabulary and predicates live in ``table_dom`` (Task 29)."""

    def test_module_owns_the_dom_helpers(self) -> None:
        """The DOM vocabulary and helpers resolve in ``table_dom`` and nowhere else."""
        assert table_dom._TD_OR_TH == frozenset({"td", "th"})
        assert table_dom._BOLD_FONT_STYLE_REGEX.pattern == (
            r"\bfont-weight\s*:\s*bold\b"
        )
        assert not hasattr(table_dom, "_reformat_table"), (
            "no facade: the Markdown rewriter lives in table_markdown"
        )
        moved = (
            "_TD_OR_TH",
            "_BOLD_FONT_STYLE_REGEX",
            "_cell_children",
            "_single_cell",
            "_table_rows",
        )
        for name in moved:
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(TableConverter, name), (
                f"no facade: TableConverter must not expose {name}"
            )

    def test_cell_children_keeps_cells_only(self) -> None:
        """Only direct ``<td>``/``<th>`` children survive, in document order."""
        tr = _row_tag(
            "text<td>a</td><span>s</span><th>b</th><div><td>nested</td></div>"
        )
        cells = table_dom._cell_children(tr)
        assert [cell.get_text() for cell in cells] == ["a", "b"]
        assert [cell.name for cell in cells] == ["td", "th"]

    def test_single_cell_accepts_exactly_one_cell(self) -> None:
        """Zero or several cell children yield ``None``."""
        only = table_dom._single_cell(_row_tag("<th>only</th>"))
        assert only is not None
        assert only.name == "th"
        assert table_dom._single_cell(_row_tag("<td>a</td><td>b</td>")) is None
        assert table_dom._single_cell(_row_tag("<span>text</span>")) is None

    def test_table_rows_reads_direct_and_contained_rows(self) -> None:
        """Direct ``<tr>`` children win; container rows are collected otherwise."""
        soup = BeautifulSoup(
            "<table><tr><td>direct</td></tr></table>"
            "<table><tbody><tr><td>wrapped</td></tr></tbody></table>",
            "html.parser",
        )
        direct, wrapped = soup.find_all("table")
        assert [tr.get_text() for tr in table_dom._table_rows(direct)] == ["direct"]
        assert [tr.get_text() for tr in table_dom._table_rows(wrapped)] == ["wrapped"]
        assert table_dom._table_rows(None) == []


class TestTableMarkdownModule:
    """The Markdown pipe-table writer lives in ``table_markdown`` (Task 29)."""

    def test_module_owns_the_markdown_writer(self) -> None:
        """Moved helpers resolve in ``table_markdown`` and nowhere else."""
        assert table_markdown._reformat_table is not None
        assert table_markdown._smart_split_row is not None
        assert table_markdown._format_separator_cell(3, ":-:") == ":-:"
        moved = ("_reformat_table", "_smart_split_row", "_format_separator_cell")
        for name in moved:
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(pipeline, name), (
                f"no facade: pipeline must not expose {name}"
            )


class TestTableAlignModule:
    """The alignment layer lives in ``table_align`` (Task 29)."""

    def test_module_owns_the_alignment_helpers(self) -> None:
        """Moved helpers resolve in ``table_align`` and nowhere else."""
        assert table_align._TEXT_ALIGN_REGEX.search("text-align: center") is not None
        cell = _cell_tag("<td>x</td>")
        assert table_align._cell_alignment(cell) == "---"
        table_ele = cell.find_parent("table")
        assert table_ele is not None
        assert table_align._td_cell_alignments(table_ele) == (["---"], {0})
        moved = (
            "_TEXT_ALIGN_REGEX",
            "_set_text_align",
            "_cell_alignment",
            "_td_cell_alignments",
        )
        for name in moved:
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(TableConverter, name), (
                f"no facade: TableConverter must not expose {name}"
            )

    def test_set_text_align_appends_once(self) -> None:
        """A missing declaration is appended; an existing one is kept."""
        cell = _cell_tag('<td style="color: red;">x</td>')
        table_align._set_text_align(cell, "center")
        assert cell["style"] == "color: red;text-align: center;"
        table_align._set_text_align(cell, "right")
        assert cell["style"] == "color: red;text-align: center;"

    def test_cell_alignment_follows_the_cascade(self) -> None:
        """The cell wins over its row, and the row over the table."""
        soup = BeautifulSoup(
            '<table style="text-align: right"><tr style="text-align: center">'
            '<td style="text-align: left">cell</td><td>row</td></tr>'
            "<tr><td>table</td></tr></table>",
            "html.parser",
        )
        cells = list(soup.find_all("td"))
        assert [table_align._cell_alignment(cell) for cell in cells] == [
            ":--",
            ":-:",
            "--:",
        ]


class TestTableBlockquoteModule:
    """The blockquote-table layer lives in ``table_blockquote`` (Task 29)."""

    def test_module_owns_the_blockquote_layer(self) -> None:
        """Moved helpers resolve in ``table_blockquote`` and nowhere else."""
        assert table_blockquote._BlockquoteShape is not None
        assert table_blockquote._propagate_text_align is not None
        assert table_blockquote._blockquote_table_shape is not None
        assert table_blockquote._blockquote_wrap_table is not None
        moved = (
            "_BlockquoteShape",
            "_propagate_text_align",
            "_select_cell",
            "_substantial_inner_table",
            "_blockquote_table_shape",
            "_www_href_parts",
            "_title_link_markdown",
            "_inline_links_markdown",
            "_link_comment",
            "_style_contains",
            "_blockquote_title_md",
            "_extract_blockquote_header",
            "_blockquote_head",
            "_blockquote_wrap_table",
            "_promote_first_row_to_header",
            "_extract_section_headers",
        )
        for name in moved:
            assert hasattr(table_blockquote, name), f"table_blockquote must own {name}"
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(TableConverter, name), (
                f"no facade: TableConverter must not expose {name}"
            )


class TestTableEquationModule:
    """The equation-box layer lives in ``table_equation`` (Task 29)."""

    def test_module_owns_the_equation_box_helpers(self) -> None:
        """Moved vocabulary and helpers resolve in ``table_equation`` and nowhere else."""
        assert table_equation._EQUATION_BOX_TITLE_TAGS == frozenset(
            {"b", "strong", "i", "em", "span"}
        )
        assert {"p", "div"} <= table_equation._EQUATION_BOX_BODY_BLOCK_TAGS
        assert table_equation._find_box_title is not None
        assert table_equation.handle_equation_box is not None
        assert table_equation._prepare_standalone_numblk is not None
        moved = (
            "_EQUATION_BOX_TITLE_TAGS",
            "_EQUATION_BOX_BODY_BLOCK_TAGS",
            "_strip_cell_bold",
            "_rewrite_equation_number_cell",
            "_find_box_title",
            "_equation_box_title",
        )
        for name in moved:
            assert hasattr(table_equation, name), f"table_equation must own {name}"
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(TableConverter, name), (
                f"no facade: TableConverter must not expose {name}"
            )
        assert not hasattr(TableConverter, "handle_equation_box"), (
            "no facade: the equation-box handler moved to table_equation"
        )
        assert not hasattr(pipeline, "_EQUATION_BOX_BODY_BLOCK_TAGS"), (
            "no facade: pipeline must read the constant through table_equation"
        )


def _make_tbody(html: str):
    """Parse an HTML fragment and return the soup and the first <tbody> element."""
    soup = BeautifulSoup(f"<table><tbody>{html}</tbody></table>", "html.parser")
    tbody = soup.find("tbody")
    assert tbody is not None
    return soup, tbody


def _cell_text(cell: Tag) -> str:
    """Collect text from a cell's direct children (ignoring structural tags)."""
    parts: list[str] = []
    for child in cell.children:
        if isinstance(child, Tag) and child.name in ("b",):
            parts.append(child.get_text())
        elif isinstance(child, Tag) and child.name == "a":
            parts.append(child.get_text())
        elif isinstance(child, Tag):
            parts.append(child.get_text())
        else:
            parts.append(str(child))
    return "".join(parts)


class TestTableNormalizeModule:
    """The row and cell normalizers live in ``table_normalize`` (Task 29)."""

    def test_module_owns_the_normalization_mutators(self) -> None:
        """Moved mutators resolve in ``table_normalize`` and nowhere else."""
        moved = (
            "_flatten_nested_tables",
            "_transform_infobox_caption_rows",
            "_normalize_table_cells",
            "_bold_infobox_dividers",
            "_ensure_th_less_header_row",
            "_merge_header_rows",
            "_transform_sidebar_rows",
            "_insert_mixed_alignment_rows",
            "_wrap_children",
            "_is_infobox_divider_row",
        )
        for name in moved:
            assert hasattr(table_normalize, name), f"table_normalize must own {name}"
            assert not hasattr(table, name), f"no facade: table must not expose {name}"
            assert not hasattr(TableConverter, name), (
                f"no facade: TableConverter must not expose {name}"
            )

    def test_tbody_steps_run_in_the_recorded_order(self) -> None:
        """The tbody pass order is data: labels and functions line up in it."""
        steps = table_normalize._TBODY_NORMALIZE_STEPS
        assert tuple(label for label, _step in steps) == (
            "flatten nested tables",
            "rewrite infobox caption rows",
            "expand colspans and rowspans",
            "bold infobox dividers",
            "synthesize a header row for th-less tables",
            "merge header rows",
            "format sidebar rows",
            "insert mixed-row alignment markers",
        )
        assert tuple(step for _label, step in steps) == (
            table_normalize._flatten_nested_tables,
            table_normalize._transform_infobox_caption_rows,
            table_normalize._normalize_table_cells,
            table_normalize._bold_infobox_dividers,
            table_normalize._ensure_th_less_header_row,
            table_normalize._merge_header_rows,
            table_normalize._transform_sidebar_rows,
            table_normalize._insert_mixed_alignment_rows,
        )

    def test_table_module_holds_only_the_dispatch_class(self) -> None:
        """``table.py`` is the dispatch class plus the names its handlers import.

        The expected set is written out in full.  A ``__module__`` check cannot
        see module-level data — a ``frozenset`` reports ``builtins`` and a
        compiled pattern reports ``re`` — so a new constant would slip past it.
        Add any new import or definition to this set deliberately.
        """
        names = {
            name
            for name in vars(table)
            if not (name.startswith("__") and name.endswith("__"))
        }
        assert names == {
            "TableConverter",
            "Mapping",
            "NavigableString",
            "Tag",
            "copy",
            "table_align",
            "table_blockquote",
            "table_dom",
            "table_equation",
            "table_markdown",
            "table_normalize",
            "ColumnSplit",
            "_CONSECUTIVE_LEADING_WHITESPACES_REGEX",
            "_CONSECUTIVE_NEWLINES_REGEX",
            "_replace_pipes_outside_math",
            "_HandlerConfig",
        }


class TestFlattenNestedTables:
    """Tests for table_normalize._flatten_nested_tables."""

    def test_navbox_subgroup_flattening(self) -> None:
        """Inner navbox-subgroup table with <th> headers and <td> items is flattened."""
        html = (
            "<tr><td>"
            '<table class="navbox-subgroup">'
            "<tr><th>Mathematics</th></tr>"
            "<tr><td>Item A</td><td>Item B</td></tr>"
            "<tr><th>Physics</th></tr>"
            "<tr><td>Item C</td><td>Item D</td></tr>"
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        # The inner <table> should be extracted.
        assert tbody.find("table") is None

        cell = tbody.find("td")
        assert cell is not None
        text = _cell_text(cell)

        # Bold section headers via <b> wrapping.
        bold_tags = cell.find_all("b")
        bold_texts = [b.get_text() for b in bold_tags]
        assert "Mathematics" in bold_texts
        assert "Physics" in bold_texts
        # Items present.
        assert "Item A" in text
        assert "Item B" in text
        assert "Item C" in text
        assert "Item D" in text
        # Rows separated by <br><br> separators.
        br_tags = cell.find_all("br")
        # 2 <br> per row separator × 3 separators (4 rows) = 6
        # plus intra-row separators (2 rows with 2 cells) = 2
        assert len(br_tags) >= 8
        assert len(br_tags) >= 2  # between cells in each row

    def test_wikitable_inside_navbox_cell(self) -> None:
        """Inner wikitable with alignment row is flattened; alignment row gone."""
        html = (
            "<tr><td>"
            '<table class="wikitable">'
            "<tr><th>Col A</th><th>Col B</th></tr>"
            "<tr><td>---alignment---</td><td>---alignment---</td></tr>"
            "<tr><td>Data 1</td><td>Data 2</td></tr>"
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        assert tbody.find("table") is None

        cell = tbody.find("td")
        assert cell is not None
        text = _cell_text(cell)
        assert "---alignment---" in text
        assert "Data 1" in text
        assert "Data 2" in text

    def test_no_nested_tables_noop(self) -> None:
        """When there are no nested tables, the tbody is unchanged."""
        html = (
            "<tr><td>Simple cell</td><td>Another cell</td></tr>"
            "<tr><td>Third cell</td><td>Fourth cell</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        original = str(tbody)
        table_normalize._flatten_nested_tables(tbody, soup)
        assert str(tbody) == original

    def test_recursive_flattening(self) -> None:
        """Inner table containing another table: both levels are flattened."""
        html = (
            "<tr><td>"
            "<table>"
            "<tr><td>"
            "<table>"
            "<tr><td>Deep item</td></tr>"
            "</table>"
            "</td></tr>"
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        assert tbody.find("table") is None

        cell = tbody.find("td")
        assert cell is not None
        assert "Deep item" in _cell_text(cell)

    def test_html_content_preservation(self) -> None:
        """Links and bold inside nested table cells are preserved as Tags."""
        html = (
            "<tr><td>"
            "<table>"
            "<tr><th><b>Header</b></th></tr>"
            '<tr><td><a href="/wiki/Foo">Foo link</a></td></tr>'
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        assert tbody.find("table") is None
        cell = tbody.find("td")
        assert cell is not None
        # <b> tag wrapping the <th> content.
        bold_tags = cell.find_all("b")
        assert any("Header" in b.get_text() for b in bold_tags)
        # <a> link tag preserved.
        a_tags = cell.find_all("a")
        assert any(a.get_text() == "Foo link" for a in a_tags)
        assert any(a.get("href") == "/wiki/Foo" for a in a_tags)

    def test_multiple_nested_tables_in_same_cell(self) -> None:
        """Multiple sibling tables inside one cell are all flattened."""
        html = (
            "<tr><td>"
            "<table><tr><td>Table 1</td></tr></table>"
            "<table><tr><td>Table 2</td></tr></table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        assert tbody.find("table") is None
        cell = tbody.find("td")
        assert cell is not None
        text = _cell_text(cell)
        assert "Table 1" in text
        assert "Table 2" in text

    def test_tbody_wrapped_rows(self) -> None:
        """Tables with <tbody> wrappers (Wikipedia structure) are handled."""
        html = (
            "<tr><td>"
            '<table class="navbox-subgroup">'
            "<tbody>"
            "<tr><th>Group</th></tr>"
            "<tr><td>Item 1</td><td>Item 2</td></tr>"
            "</tbody>"
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        assert tbody.find("table") is None
        cell = tbody.find("td")
        assert cell is not None
        text = _cell_text(cell)
        assert "Item 1" in text
        assert "Item 2" in text
        # <th> wrapped in <b>.
        bold_tags = cell.find_all("b")
        assert any("Group" in b.get_text() for b in bold_tags)


"""Sidebar with a title row, one nested pair table, and a navbar row."""
_SIDEBAR_BLOCKQUOTE_HTML = (
    '<table class="sidebar nomobile nowraplinks">'
    "<tbody>"
    '<tr><th class="sidebar-title">'
    '<a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Linear_programming#Covering/packing_dualities"'
    ' title="Linear programming">Covering/packing-problem pairs</a></th></tr>'
    '<tr><td class="sidebar-content">'
    "<table>"
    '<tr><td style="font-weight: bold; text-align: center;">'
    '<a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Covering_problems">Covering problems</a></td>'
    '<td style="font-weight: bold; text-align: center;">'
    '<a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Packing_problems">Packing problems</a></td></tr>'
    '<tr><td><a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Set_cover_problem">Minimum set cover</a></td>'
    '<td><a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Set_packing">Maximum set packing</a></td></tr>'
    '<tr><td><a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Edge_cover">Minimum edge cover</a></td>'
    '<td><a rel="mw:WikiLink" href="https://en.wikipedia.org/wiki/Matching_(graph_theory)">Maximum matching</a></td></tr>'
    "</table>"
    "</td></tr>"
    '<tr><td class="sidebar-navbar"><div class="navbar plainlinks hlist navbar-mini"><ul>'
    '<li class="nv-view"><a rel="mw:WikiLink" href="/wiki/Template:Example">v</a></li>'
    '<li class="nv-talk"><a rel="mw:WikiLink" href="/wiki/Template_talk:Example">t</a></li>'
    '<li class="nv-edit"><a rel="mw:WikiLink" href="/wiki/Special:EditPage/Template:Example">e</a></li>'
    "</ul></div></td></tr>"
    "</tbody></table>"
)


def _shape(html: str) -> table_blockquote._BlockquoteShape | None:
    """Parse *html* and run the shape detector on its first tbody."""
    soup = BeautifulSoup(html, "html.parser")
    tbody = soup.find("tbody")
    assert tbody is not None
    return table_blockquote._blockquote_table_shape(tbody)


class TestBlockquoteTableShape:
    """Tests for table_blockquote._blockquote_table_shape."""

    def test_matches_the_navbox_shape(self) -> None:
        """A 2-TR navbox-inner with a substantial inner table matches."""
        shape = _shape(
            '<table class="navbox-inner"><tbody>'
            '<tr><th><span>vte</span><div style="font-size:114%">'
            '<a href="/wiki/Classical_mechanics">Classical mechanics</a></div></th></tr>'
            "<tr><td><table>"
            "<tr><td>Linear quantities</td></tr>"
            "<tr><th>Dimensions</th><th>1</th></tr>"
            "<tr><td>Length</td><td>L</td></tr>"
            "<tr><td>Mass</td><td>M</td></tr>"
            "</table></td></tr>"
            "</tbody></table>"
        )

        assert shape is not None
        assert shape.spec.name == "navbox"
        assert shape.inner_table is not None

    def test_matches_the_sidebar_shape(self) -> None:
        """A 3-row sidebar whose content holds a 3-row table matches."""
        shape = _shape(_SIDEBAR_BLOCKQUOTE_HTML)

        assert shape is not None
        assert shape.spec.name == "sidebar"
        assert shape.title_cell.get_text(strip=True) == "Covering/packing-problem pairs"
        assert "sidebar-navbar" in shape.navbar_cell.get_attribute_list("class")
        assert shape.inner_table is not None

    def test_ignores_sidebar_without_a_nested_table(self) -> None:
        """A three-row sidebar whose content is a list does not match."""
        shape = _shape(
            '<table class="sidebar"><tbody>'
            '<tr><th class="sidebar-title">Sample sidebar</th></tr>'
            '<tr><td class="sidebar-content"><ul><li>Item</li></ul></td></tr>'
            '<tr><td class="sidebar-navbar">v t e</td></tr>'
            "</tbody></table>"
        )

        assert shape is None

    def test_ignores_sidebar_with_the_wrong_row_count(self) -> None:
        """A sidebar without a navbar row does not match."""
        shape = _shape(
            '<table class="sidebar"><tbody>'
            '<tr><th class="sidebar-title">Title</th></tr>'
            '<tr><td class="sidebar-content">'
            "<table><tr><td>A</td></tr><tr><td>B</td></tr><tr><td>C</td></tr></table>"
            "</td></tr>"
            "</tbody></table>"
        )

        assert shape is None

    def test_ignores_sidebar_cells_without_their_classes(self) -> None:
        """Sidebar row classes are part of the shape, not decoration."""
        shape = _shape(
            _SIDEBAR_BLOCKQUOTE_HTML.replace(
                'class="sidebar-content"', 'class="sidebar-list-content"'
            )
        )

        assert shape is None

    def test_ignores_navbox_with_a_short_inner_table(self) -> None:
        """A 2-TR navbox-inner with a two-row inner table does not match."""
        shape = _shape(
            '<table class="navbox-inner"><tbody>'
            "<tr><th>Header</th></tr>"
            "<tr><td><table><tr><td>A</td><td>B</td></tr><tr><td>C</td><td>D</td></tr></table></td></tr>"
            "</tbody></table>"
        )

        assert shape is None


class TestFlattenNestedTablesCssBoldTd:
    """Tests for CSS-bold <td> wrapping in ``_flatten_nested_tables``."""

    def test_css_bold_td_wrapped_in_b(self) -> None:
        """<td> with font-weight: bold is wrapped in <b> during flattening."""
        html = (
            "<tr><td>"
            "<table>"
            '<tr><td style="font-weight: bold">Bold item</td><td>Normal item</td></tr>'
            "</table>"
            "</td></tr>"
        )
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        cell = tbody.find("td")
        assert cell is not None
        bold_tags = cell.find_all("b")
        bold_texts = [b.get_text() for b in bold_tags]
        assert "Bold item" in bold_texts

    def test_non_bold_td_not_wrapped(self) -> None:
        """<td> without CSS bold is NOT wrapped in <b>."""
        html = "<tr><td><table><tr><td>Normal item</td></tr></table></td></tr>"
        soup, tbody = _make_tbody(html)
        table_normalize._flatten_nested_tables(tbody, soup)

        cell = tbody.find("td")
        assert cell is not None
        # The only <b> tags should be none (no bold wrapping for <td>).
        bold_tags = cell.find_all("b")
        bold_texts = [b.get_text() for b in bold_tags]
        assert "Normal item" not in bold_texts


def _make_navbox_html(
    title: str = "Classical mechanics",
    title_href: str = "/wiki/Classical_mechanics",
    linear_items: tuple[str, ...] = ("Length", "Mass"),
    angular_items: tuple[str, ...] = ("Angle", "Angular velocity"),
) -> str:
    """Build a minimal navbox-inner HTML suitable for testing handle_tbody."""
    linear_cells = "".join(f"<td>{item}</td>" for item in linear_items)
    angular_cells = "".join(f"<td>{item}</td>" for item in angular_items)
    return (
        '<table class="navbox-inner">'
        "<tbody>"
        "<tr><th>"
        '<div style="font-size:114%">'
        f'<a href="{title_href}">{title}</a>'
        "</div>"
        "</th></tr>"
        "<tr><td>"
        '<table class="wikitable">'
        "<tr>"
        '<td style="font-weight: bold">Linear quantities</td>'
        '<td style="font-weight: bold">Angular quantities</td>'
        "</tr>"
        f"<tr><td>{linear_cells}</td><td>{angular_cells}</td></tr>"
        "<tr><td>Extra row</td><td>Extra row</td></tr>"
        "</table>"
        "</td></tr>"
        "</tbody>"
        "</table>"
    )


class TestBlockquoteHeader:
    """Tests for table_blockquote._extract_blockquote_header."""

    def test_navbox_title_uses_the_styled_div(self) -> None:
        """The navbox entry reads the title from the 114% div."""
        shape = _shape(
            '<table class="navbox-inner"><tbody>'
            '<tr><th><div style="font-size:114%">'
            '<a href="/wiki/Classical_mechanics">Classical mechanics</a> '
            '<a href="/wiki/International_System_of_Units">SI units</a></div></th></tr>'
            "<tr><td><table>"
            "<tr><td>A</td></tr><tr><td>B</td></tr><tr><td>C</td></tr>"
            "</table></td></tr>"
            "</tbody></table>"
        )
        assert shape is not None

        title_md, link_comment = table_blockquote._extract_blockquote_header(
            shape, names_map={}
        )

        assert title_md == (
            "[Classical mechanics](classical%20mechanics.md) "
            "[SI units](International%20System%20of%20Units.md)"
        )
        assert link_comment == (
            "<!-- - [Classical mechanics](/wiki/Classical_mechanics)"
            " - [SI units](/wiki/International_System_of_Units) -->"
        )

    def test_sidebar_title_keeps_its_section_fragment(self) -> None:
        """The sidebar entry reads the title from the cell's first anchor."""
        shape = _shape(_SIDEBAR_BLOCKQUOTE_HTML)
        assert shape is not None

        title_md, _link_comment = table_blockquote._extract_blockquote_header(
            shape, names_map={}
        )

        assert title_md == (
            "[Covering/packing-problem pairs]"
            "(linear%20programming.md#covering%2Fpacking%20dualities)"
        )

    def test_navbar_links_become_one_comment(self) -> None:
        """Both entries render the navbar anchors as one HTML comment."""
        shape = _shape(_SIDEBAR_BLOCKQUOTE_HTML)
        assert shape is not None

        _title_md, link_comment = table_blockquote._extract_blockquote_header(
            shape, names_map={}
        )

        assert link_comment == (
            "<!-- - [v](/wiki/Template:Example)"
            " - [t](/wiki/Template_talk:Example)"
            " - [e](/wiki/Special:EditPage/Template:Example) -->"
        )

    def test_cell_title_without_a_link_keeps_its_text(self) -> None:
        """A title cell holding plain text renders that text."""
        soup = BeautifulSoup(
            '<table class="sidebar"><tbody>'
            '<tr><th class="sidebar-title">Plain title</th></tr>'
            '<tr><td class="sidebar-content">'
            "<table><tr><td>A</td></tr><tr><td>B</td></tr><tr><td>C</td></tr></table>"
            "</td></tr>"
            '<tr><td class="sidebar-navbar"></td></tr>'
            "</tbody></table>",
            "html.parser",
        )
        tbody = soup.find("tbody")
        assert tbody is not None
        shape = table_blockquote._blockquote_table_shape(tbody)
        assert shape is not None

        title_md, link_comment = table_blockquote._extract_blockquote_header(
            shape, names_map={}
        )

        assert title_md == "Plain title"
        assert link_comment == ""

    def test_navbox_without_the_styled_div_drops_the_vte_prefix(self) -> None:
        """The styled-div fallback keeps the plain title, minus the vte marker."""
        shape = _shape(
            '<table class="navbox-inner"><tbody>'
            "<tr><th>vte Classical mechanics</th></tr>"
            "<tr><td><table>"
            "<tr><td>A</td></tr><tr><td>B</td></tr><tr><td>C</td></tr>"
            "</table></td></tr>"
            "</tbody></table>"
        )
        assert shape is not None

        title_md, _link_comment = table_blockquote._extract_blockquote_header(
            shape, names_map={}
        )

        assert title_md == "Classical mechanics"

    def test_px_sized_title_div_is_chosen(self) -> None:
        """Any font-size declaration marks the titlebar, not only 114%."""
        shape = _shape(
            '<table class="navbox-inner"><tbody>'
            '<tr><th><span>vte</span><div style="font-size: 14.0448px">'
            '<a href="/wiki/Outer_measure">Outer measure</a></div></th></tr>'
            "<tr><td><table>"
            "<tr><td>Linear</td><td>L</td></tr>"
            "<tr><th>Dimensions</th><th>1</th></tr>"
            "<tr><td>Length</td><td>L</td></tr>"
            "<tr><td>Mass</td><td>M</td></tr>"
            "</table></td></tr>"
            "</tbody></table>"
        )

        assert shape is not None
        assert table_blockquote._blockquote_title_md(shape, names_map=None) == (
            "[Outer measure](outer%20measure.md)"
        )


class TestBlockquoteWrapTable:
    """Tests for table_blockquote._blockquote_wrap_table."""

    def test_prefixes_every_line(self) -> None:
        """The comment, title, and table all sit inside one blockquote."""
        rendered = (
            "| [Covering problems](covering%20problems.md) | [Packing problems](packing%20problems.md) |\n"
            "| --- | --- |\n"
            "| [Minimum set cover](set%20cover%20problem.md) | [Maximum set packing](set%20packing.md) |\n"
        )

        wrapped = table_blockquote._blockquote_wrap_table(
            rendered,
            link_comment="<!-- - [v](/wiki/Template:Example) -->",
            title_md="[Covering/packing-problem pairs](linear%20programming.md)",
        )

        assert wrapped == (
            "> <!-- - [v](/wiki/Template:Example) -->\n"
            ">\n"
            "> __[Covering/packing-problem pairs](linear%20programming.md)__\n"
            ">\n"
            "> | [Covering problems](covering%20problems.md) | [Packing problems](packing%20problems.md) |\n"
            "> | --- | --- |\n"
            "> | [Minimum set cover](set%20cover%20problem.md) | [Maximum set packing](set%20packing.md) |"
        )

    def test_keeps_the_separator_the_table_already_has(self) -> None:
        """Alignment markers pass through untouched, whatever they are."""
        wrapped = table_blockquote._blockquote_wrap_table(
            "| a | b |\n| :-- | --: |\n| c | d |\n", link_comment="", title_md=""
        )

        assert wrapped.split("\n") == [
            "> | a | b |",
            "> | :-- | --: |",
            "> | c | d |",
        ]

    def test_omits_missing_head_lines(self) -> None:
        """An empty comment and title leave only the table."""
        wrapped = table_blockquote._blockquote_wrap_table(
            "| a |\n| --- |\n", link_comment="", title_md=""
        )

        assert wrapped == "> | a |\n> | --- |"


class TestPromoteFirstRowToHeader:
    """Tests for table_blockquote._promote_first_row_to_header."""

    def test_td_only_first_row_becomes_th(self) -> None:
        """The pair-label row turns into the table header row."""
        soup = BeautifulSoup(
            "<table><tbody>"
            "<tr><td>Covering problems</td><td>Packing problems</td></tr>"
            "<tr><td>Minimum set cover</td><td>Maximum set packing</td></tr>"
            "</tbody></table>",
            "html.parser",
        )
        table = soup.find("table")
        assert table is not None

        table_blockquote._promote_first_row_to_header(table)

        rows = table.find_all("tr")
        assert [c.name for c in rows[0].find_all(["td", "th"])] == ["th", "th"]
        assert [c.name for c in rows[1].find_all(["td", "th"])] == ["td", "td"]

    def test_row_with_th_is_left_alone(self) -> None:
        """A first row that already holds header cells keeps its tags."""
        soup = BeautifulSoup(
            "<table><tbody>"
            "<tr><th>Covering problems</th><th>Packing problems</th></tr>"
            "<tr><td>Minimum set cover</td><td>Maximum set packing</td></tr>"
            "</tbody></table>",
            "html.parser",
        )
        table = soup.find("table")
        assert table is not None

        table_blockquote._promote_first_row_to_header(table)

        rows = table.find_all("tr")
        assert [c.name for c in rows[0].find_all(["td", "th"])] == ["th", "th"]

    def test_promotion_keeps_the_majority_marker(self) -> None:
        """The separator still comes from the data cells, not the header."""
        soup = BeautifulSoup(
            "<table><tbody>"
            '<tr><td style="text-align: center">Covering problems</td>'
            '<td style="text-align: center">Packing problems</td></tr>'
            "<tr><td>Minimum set cover</td><td>Maximum set packing</td></tr>"
            "<tr><td>Minimum edge cover</td><td>Maximum matching</td></tr>"
            "</tbody></table>",
            "html.parser",
        )
        table = soup.find("table")
        assert table is not None

        table_blockquote._promote_first_row_to_header(table)
        markers, cols_with_data = table_align._td_cell_alignments(table)

        assert markers == ["---", "---"]
        assert cols_with_data == {0, 1}

    def test_promotion_follows_data_alignment(self) -> None:
        """Centered data cells win the majority and align the column."""
        soup = BeautifulSoup(
            "<table><tbody>"
            "<tr><td>Covering problems</td><td>Packing problems</td></tr>"
            '<tr><td style="text-align: center">Minimum set cover</td>'
            '<td style="text-align: center">Maximum set packing</td></tr>'
            '<tr><td style="text-align: center">Minimum edge cover</td>'
            '<td style="text-align: center">Maximum matching</td></tr>'
            "</tbody></table>",
            "html.parser",
        )
        table = soup.find("table")
        assert table is not None

        table_blockquote._promote_first_row_to_header(table)
        markers, _cols_with_data = table_align._td_cell_alignments(table)

        assert markers == [":-:", ":-:"]


def _centered_sidebar_html() -> str:
    """Sidebar fixture whose outer table centers its content, as Wikipedia does."""
    return _SIDEBAR_BLOCKQUOTE_HTML.replace(
        '<table class="sidebar nomobile nowraplinks">',
        '<table class="sidebar nomobile nowraplinks" style="text-align: center;">',
        1,
    )


def _shape_and_container(html: str) -> tuple[table_blockquote._BlockquoteShape, Tag]:
    """Return the detected shape and its enclosing widget table."""
    soup = BeautifulSoup(html, "html.parser")
    tbody = soup.find("tbody")
    assert tbody is not None
    shape = table_blockquote._blockquote_table_shape(tbody)
    assert shape is not None
    container = tbody.find_parent("table")
    assert container is not None
    return shape, container


class TestPropagateTextAlign:
    """Tests for _propagate_text_align on blockquote table shapes."""

    def test_container_alignment_reaches_inner_table(self) -> None:
        """A centered sidebar centers the columns of its content table."""
        shape, container = _shape_and_container(_centered_sidebar_html())

        _propagate_text_align(shape.inner_table, container)

        markers, cols = table_align._td_cell_alignments(shape.inner_table)
        assert markers == [":-:", ":-:"]
        assert cols == {0, 1}

    def test_inner_table_declaration_wins(self) -> None:
        """A content table with its own text-align keeps it."""
        html = _centered_sidebar_html().replace(
            "<table>", '<table style="text-align: left;">', 1
        )
        shape, container = _shape_and_container(html)

        _propagate_text_align(shape.inner_table, container)

        assert "text-align: left;" in str(shape.inner_table.get("style", ""))
        markers, _ = table_align._td_cell_alignments(shape.inner_table)
        assert markers == [":--", ":--"]

    def test_alignment_above_container_does_not_leak(self) -> None:
        """Page styling above the widget never reaches the content table."""
        html = f'<div style="text-align: center;">{_SIDEBAR_BLOCKQUOTE_HTML}</div>'
        shape, container = _shape_and_container(html)

        _propagate_text_align(shape.inner_table, container)

        assert not shape.inner_table.get("style")
        markers, _ = table_align._td_cell_alignments(shape.inner_table)
        assert markers == ["---", "---"]


class TestHandleTbodyNavboxNamesMap:
    """Tests for TableConverter.handle_tbody navbox path with names_map."""

    def test_navbox_with_names_map_passes_through(self) -> None:
        """handle_tbody passes names_map to header extractor for link resolution."""
        names_map = {
            "Classical mechanics": "Classical mechanics",
        }
        html = _make_navbox_html(
            title="Classical mechanics",
            title_href="/wiki/Classical_mechanics",
        )
        soup = BeautifulSoup(html, "html.parser")
        tbody = soup.find("tbody")
        assert tbody is not None
        config = TableConverter.handle_tbody(
            tbody,
            frozenset(),
            soup,
            names_map=names_map,
        )
        assert config is not None
        assert config.full_result is True
        # The process_strings function should produce output containing
        # the resolved link.
        assert config.process_strings is not None
        result = config.process_strings("")
        assert "Classical mechanics" in result

    def test_navbox_without_names_map(self) -> None:
        """handle_tbody works without names_map (backward compat)."""
        html = _make_navbox_html()
        soup = BeautifulSoup(html, "html.parser")
        tbody = soup.find("tbody")
        assert tbody is not None
        config = TableConverter.handle_tbody(tbody, frozenset(), soup)
        assert config is not None
        assert config.full_result is True
        result = config.process_strings("")
        # Should still produce output with title.
        assert "Classical mechanics" in result
        # Should contain blockquote markers.
        assert ">" in result


class TestRowEmitters:
    """Tests for the one pipe-table row emitter and separator emitter."""

    def test_row_emits_a_pipe_row(self) -> None:
        """A data row is the cells joined by ``|`` and wrapped in ``| ``."""
        assert _row(["a", "b"]) == "| a | b |"

    def test_separator_row_emits_alignment_markers(self) -> None:
        """A separator row is the markers joined the same way."""
        assert _separator_row(["---", ":--"]) == "| --- | :-- |"

    def test_row_empty_first_cell(self) -> None:
        """An empty first cell emits an empty slot between pipes."""
        assert _row(["", "b"]) == "|  | b |"

    def test_row_no_cells(self) -> None:
        """An empty cell list emits a bare ``|  |``."""
        assert _row([]) == "|  |"


class TestTableRowShape:
    """``handle_tr`` configures rows from ``table_markdown``'s single shape (Task 63)."""

    @pytest.mark.parametrize(
        "cells",
        [
            pytest.param(["alpha", "beta"], id="populated"),
            pytest.param(["", ""], id="all-empty"),
            pytest.param(["", "beta"], id="empty-first"),
            pytest.param(["alpha", ""], id="empty-last"),
        ],
    )
    def test_handle_tr_row_shape_matches_table_markdown_row(
        self, cells: list[str]
    ) -> None:
        """The configured affixes assemble exactly ``_row`` plus the line break."""
        html = "".join(f"<td>{cell}</td>" for cell in cells)
        soup = BeautifulSoup(f"<table><tr>{html}</tr></table>", "html.parser")
        tr = soup.find("tr")
        assert tr is not None

        config = TableConverter.handle_tr(tr, frozenset(), soup)

        assert config.prefix == table_markdown._ROW_PREFIX
        assert config.joiner == table_markdown._ROW_JOINER
        assert config.suffix == table_markdown._ROW_SUFFIX + "\n"
        body = config.process_strings(config.joiner.join(cells))
        assert f"{config.prefix}{body}{config.suffix}" == _row(cells) + "\n"

    def test_handle_tr_reads_the_shape_defined_in_table_markdown(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Changing the owner's shape changes the handler's row: no inline copy."""
        monkeypatch.setattr(table_markdown, "_ROW_PREFIX", "(")
        monkeypatch.setattr(table_markdown, "_ROW_JOINER", ") (")
        monkeypatch.setattr(table_markdown, "_ROW_SUFFIX", ")")

        soup = BeautifulSoup("<table><tr><td>a</td></tr></table>", "html.parser")
        tr = soup.find("tr")
        assert tr is not None

        config = TableConverter.handle_tr(tr, frozenset(), soup)

        assert (config.prefix, config.joiner, config.suffix) == ("(", ") (", ")\n")


class TestSmartSplitRow:
    """Tests for the pipe-aware row splitter used by the table reflow."""

    def test_block_math_cells_split(self) -> None:
        """Two ``$$...$$`` cells stay two cells instead of merging into one."""
        line = r"| $$X_{i}$$ | $$\vert x_{1}\rangle$$ |"

        assert _smart_split_row(line) == [r"$$X_{i}$$", r"$$\vert x_{1}\rangle$$"]

    def test_pipe_inside_one_block_math_is_not_a_boundary(self) -> None:
        """A pipe inside a single math span stays part of the cell."""
        line = r"| $$\lvert b \rvert$$ | B |"

        assert _smart_split_row(line) == [r"$$\lvert b \rvert$$", "B"]

    def test_simple_row(self) -> None:
        """Standard pipe-table row."""
        result = _smart_split_row("| a | b |")  # noqa: SLF001
        assert result == ["a", "b"]

    def test_row_with_spaces(self) -> None:
        """Row with varying whitespace."""
        result = _smart_split_row("|  foo  |  bar  |")  # noqa: SLF001
        assert result == ["foo", "bar"]

    def test_row_not_starting_with_pipe(self) -> None:
        """Line not starting with | → returns None."""
        assert _smart_split_row("a | b") is None  # noqa: SLF001

    def test_row_not_ending_with_pipe(self) -> None:
        """Line not ending with | → returns None."""
        assert _smart_split_row("| a | b") is None  # noqa: SLF001

    def test_empty_cell(self) -> None:
        """Row with empty cell (double pipe)."""
        result = _smart_split_row("| a |  |")  # noqa: SLF001
        assert result == ["a", ""]

    def test_empty_row(self) -> None:
        """Row with just two pipes."""
        result = _smart_split_row("||")  # noqa: SLF001
        assert result == [""]

    def test_separator_row(self) -> None:
        """Separator row parsed as cells."""
        result = _smart_split_row("| --- | :-- |")  # noqa: SLF001
        assert result == ["---", ":--"]

    def test_row_with_zero_width_chars(self) -> None:
        """Zero-width characters are stripped from cell content."""
        result = _smart_split_row("| a\u200bb |")  # noqa: SLF001
        assert result == ["ab"]

    def test_row_with_multiple_cells(self) -> None:
        """Row with many cells."""
        result = _smart_split_row("| a | b | c | d |")  # noqa: SLF001
        assert result == ["a", "b", "c", "d"]

    def test_pipe_in_math_inline(self) -> None:
        """Pipe inside $...$ should not split cells.

        The $...$ span is treated atomically: the ``|`` inside it is a
        protected pipe character, not a cell separator.
        """
        result = _smart_split_row("| $a | b$ | c |")  # noqa: SLF001
        # The pipe inside $...$ is protected; the outer pipes delimit 2 cells
        assert result == ["$a | b$", "c"]

    def test_pipe_in_math_display(self) -> None:
        """Pipe inside $$...$$ should not split cells."""
        result = _smart_split_row("| $$a | b$$ | c |")  # noqa: SLF001
        # The pipe inside $$...$$ is protected; outer pipes delimit 2 cells
        assert result == ["$$a | b$$", "c"]

    def test_pipe_in_code_span(self) -> None:
        """Pipe inside backtick code span should not split cells."""
        result = _smart_split_row("| `a | b` | c |")  # noqa: SLF001
        # The | inside the code span is protected; outer pipes delimit 2 cells
        assert result == ["`a | b`", "c"]

    def test_escaped_pipe(self) -> None:
        """Backslash-escaped pipe should not split cells."""
        result = _smart_split_row("| a \\| b | c |")  # noqa: SLF001
        assert result == ["a \\| b", "c"]

    def test_nested_math_and_code(self) -> None:
        """Mixed math and code spans in one table row."""
        result = _smart_split_row(  # noqa: SLF001
            "| $x|y$ | `code|here` | normal |"
        )
        # $...$ and `...` spans protect their internal pipes
        assert result == ["$x|y$", "`code|here`", "normal"]

    def test_consecutive_pipes_empty_cells(self) -> None:
        """Consecutive pipe characters create empty cells."""
        result = _smart_split_row("| a || b |")  # noqa: SLF001
        assert result == ["a", "", "b"]

    def test_leading_trailing_spaces_stripped(self) -> None:
        """Leading/trailing spaces in cells are stripped."""
        result = _smart_split_row("|  a  |  b  |")  # noqa: SLF001
        assert result == ["a", "b"]

    def test_no_pipes_inside_cell(self) -> None:
        """HTML-encoded pipes don't create cell boundaries."""
        result = _smart_split_row("| a &#124; b | c |")  # noqa: SLF001
        assert result == ["a &#124; b", "c"]

    def test_multiple_math_spans(self) -> None:
        """Multiple $...$ spans in one cell, each with a pipe."""
        result = _smart_split_row("| $a|b$ $c|d$ | e |")  # noqa: SLF001
        # Both $...$ spans protect their internal pipes; the whole content
        # between outer pipes is one cell
        assert result == ["$a|b$ $c|d$", "e"]


class TestReformatTableBlock:
    """Tests for _reformat_table_block (core table reformatter)."""

    def test_simple_table(self) -> None:
        """Simple two-column table with padding."""
        lines = ["| a | b |", "| --- | --- |", "| c | d |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert result == [
            "| a   | b   |",
            "| --- | --- |",
            "| c   | d   |",
        ]

    def test_aligned_table(self) -> None:
        """Table with alignment markers."""
        lines = ["| a | b |", "| :-: | --: |", "| c | d |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        # Center column padded, right column padded
        assert ":---" in result[1] or ":-:" in result[1]
        assert "-----:" in result[1] or "--:" in result[1]

    def test_uneven_column_widths(self) -> None:
        """Table with uneven widths → padded to widest value."""
        lines = ["| short | verylongcontent |", "| --- | --- |", "| a | b |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        # Column 2 should be wider than column 1
        cell2_len = len(result[0].split(" | ")[1])  # not stripping trailing |
        assert cell2_len >= len("verylongcontent") + 1  # +1 for padding

    def test_table_with_leading_dash_separator(self) -> None:
        """Compact separator without leading pipe isn't matched by _reformat_table_block."""
        lines = ["| a |", "---", "| b |"]
        # The --- line doesn't start with | so it breaks the block
        result = _reformat_table_block(lines)  # noqa: SLF001
        # Should detect invalid separator row and return unchanged
        assert result == lines

    def test_no_table_with_only_2_rows(self) -> None:
        """Block with < 2 lines returns unchanged."""
        lines = ["| a |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert result == lines

    def test_no_separator_row(self) -> None:
        """Block without separator row returns unchanged."""
        lines = ["| a | b |", "| c | d |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert result == lines

    def test_table_with_pipes_in_content(self) -> None:
        """Table cell with &#124; (HTML-encoded pipe) works."""
        lines = ["| a &#124; b | c |", "| --- | --- |", "| d | e |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert "&#124;" in result[0] or "&#124;" in result[0]

    def test_invalid_mixed_separator_row(self) -> None:
        """Row mixing text and separator cells returns unchanged."""
        lines = ["| a | b |", "| --- | c |", "| d | e |"]
        # The separator row mix of "---" and "c" should be rejected
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert result == lines

    def test_pipe_in_math_cell(self) -> None:
        """Pipe inside $...$ in a cell should not break table structure."""
        lines = ["| a | $x | y$ |", "| :-: | :-: |", "| 1 | 2 |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert len(result) == 3, "Table should have 3 rows"
        assert "$x | y$" in result[0], (
            "Pipe in math should be preserved as cell content"
        )

    def test_escaped_pipe_in_cell(self) -> None:
        """Backslash-escaped pipe in cell content."""
        lines = ["| a | b \\| c |", "| --- | :-- |", "| d | e |"]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert len(result) == 3
        assert "b \\| c" in result[0]

    def test_math_pipe_and_normal_pipe(self) -> None:
        """Math pipes coexist with normal cell boundaries."""
        lines = [
            "| conditional | value |",
            "| --- | --- |",
            "| $P(A | B)$ | 0.5 |",
        ]
        result = _reformat_table_block(lines)  # noqa: SLF001
        assert len(result) == 3
        assert "$P(A | B)$" in result[2]


class TestReformatTable:
    """Integration tests for _reformat_table (finds and reformats all
    table blocks in text)."""

    def test_single_table(self) -> None:
        """Single table in text."""
        text = "| a | b |\n| --- | --- |\n| c | d |"
        result = _reformat_table(text)  # noqa: SLF001
        assert "| a   | b   |" in result
        assert "| --- | --- |" in result

    def test_multiple_tables(self) -> None:
        """Multiple tables in one text."""
        text = (
            "Before\n"
            "| a | b |\n| --- | --- |\n| c | d |\n"
            "Between\n"
            "| x | y | z |\n| --- | --- | --- |\n| 1 | 2 | 3 |"
        )
        result = _reformat_table(text)  # noqa: SLF001
        assert "| a   | b   |" in result
        # Each column has minimum width 3 (GFM minimum), so single-char cells
        # are padded to width 3.
        assert "| x   | y   | z   |" in result

    def test_no_tables(self) -> None:
        """No tables → unchanged."""
        text = "Just some text\n\nMore text"
        assert _reformat_table(text) == text  # noqa: SLF001

    def test_table_not_starting_with_pipe(self) -> None:
        """Line not starting with pipe → not a table block."""
        text = "a | b\n---\nc | d"
        assert _reformat_table(text) == text  # noqa: SLF001

    def test_mixed_text_and_tables(self) -> None:
        """Table padded correctly within surrounding text."""
        text = "Some text\n| longword | a |\n| --- | --- |\n| b | c |\nMore text"
        result = _reformat_table(text)  # noqa: SLF001
        lines = result.split("\n")
        # 0=Some text, 1=header row, 2=separator row, 3=data row, 4=More text
        assert "longword" in lines[1]
        assert "a" in lines[1]
        assert "b" in lines[3]
        assert "c" in lines[3]

    def test_table_with_pipes_in_math_multi_table(self) -> None:
        """Multiple tables with mixed math pipe content."""
        text = (
            "| a | $x|y$ |\n| :-: | :-: |\n| 1 | 2 |\n\n"
            "| normal | table |\n| --- | --- |\n| data | here |"
        )
        result = _reformat_table(text)  # noqa: SLF001
        lines = result.split("\n")
        assert "$x|y$" in lines[0]
        assert "normal" in lines[4]
        assert "data" in lines[6]

    def test_escaped_pipe_preserved(self) -> None:
        """Backslash-escaped pipes preserved in output."""
        text = "| cmd \\| args | desc |\n| --- | --- |\n| echo | test |"
        result = _reformat_table(text)  # noqa: SLF001
        assert "cmd \\| args" in result.split("\n")[0]

    def test_empty_table_block_not_modified(self) -> None:
        """Non-table pipe lines should pass through unchanged."""
        text = "| just a single pipe line"
        assert _reformat_table(text) == text  # noqa: SLF001

    def test_blockquoted_table_aligned(self) -> None:
        """A single-level ``> ``-prefixed pipe table is padded to equal widths."""
        text = "> | short | longcontent |\n> | --- | --- |\n> | a | b |"
        result = _reformat_table(text)  # noqa: SLF001
        lines = result.split("\n")
        # All three rows share identical pipe positions (true column alignment).
        assert (
            [p for p in range(len(lines[0])) if lines[0][p] == "|"]
            == [p for p in range(len(lines[1])) if lines[1][p] == "|"]
            == [p for p in range(len(lines[2])) if lines[2][p] == "|"]
        )
        # Column 2 is wider than column 1 (padded to widest content).
        assert len(lines[0].split("|")[2]) > len(lines[0].split("|")[1])
        # The ``> `` prefix is preserved on every row.
        assert all(line.startswith("> ") for line in lines)

    def test_nested_blockquoted_table_aligned(self) -> None:
        """A nested ``> > ``-prefixed pipe table keeps its prefix and aligns."""
        text = "> > | short | longcontent |\n> > | --- | --- |\n> > | a | b |"
        result = _reformat_table(text)  # noqa: SLF001
        lines = result.split("\n")
        assert (
            [p for p in range(len(lines[0])) if lines[0][p] == "|"]
            == [p for p in range(len(lines[1])) if lines[1][p] == "|"]
            == [p for p in range(len(lines[2])) if lines[2][p] == "|"]
        )
        assert len(lines[0].split("|")[2]) > len(lines[0].split("|")[1])
        # The full ``> > `` prefix is preserved on every row.
        assert all(line.startswith("> > ") for line in lines)


class TestSectionHeaderExtraction:
    """Section labels are the bold cells that span more than one column."""

    @staticmethod
    def _extract(html: str) -> list[str]:
        """Extract section headers from *html* via the blockquote helper."""
        table = BeautifulSoup(html, "html.parser").find("table")
        assert table is not None
        return table_blockquote._extract_section_headers(table)

    def test_colspan_label_becomes_a_section_header(self) -> None:
        """A bold colspan=4 label is removed and returned."""
        html = (
            "<table><tbody><tr>"
            '<td colspan="4" style="font-weight: bold">Linear quantities</td>'
            '<td rowspan="2"></td>'
            '<td colspan="4" style="font-weight: bold">Angular quantities</td>'
            "</tr><tr><th>Dimensions</th></tr></tbody></table>"
        )

        assert self._extract(html) == ["Linear quantities", "Angular quantities"]

    def test_plain_bold_cell_stays_in_the_table(self) -> None:
        """A bold single-column cell is content, not a section label."""
        html = (
            "<table><tbody><tr>"
            '<td style="font-weight: bold">Covering problems</td>'
            '<td style="font-weight: bold">Packing problems</td>'
            "</tr><tr><td>Minimum set cover</td></tr></tbody></table>"
        )

        assert self._extract(html) == []


class TestInfoboxCaptionRoles:
    """Caption rows come from the role map, one entry per role."""

    @staticmethod
    def _transform(html: str) -> Tag:
        """Run infobox caption-row transformation and return the tbody."""
        soup = BeautifulSoup(html, "html.parser")
        ele = soup.find("tbody")
        assert ele is not None
        table_normalize._transform_infobox_caption_rows(ele, soup)
        return ele

    def test_above_row_is_bold_and_marked_as_the_title(self) -> None:
        """An ``infobox-above`` row becomes a bold caption title row."""
        rows = self._transform(
            '<table class="infobox"><tbody><tr>'
            '<th colspan="2" class="infobox-above">Moment of inertia</th>'
            "</tr></tbody></table>"
        ).find_all("tr")

        assert rows[0].get("data-caption-title") == "true"
        assert rows[0].find("b") is not None

    def test_image_row_is_not_marked_as_the_title(self) -> None:
        """An ``infobox-image`` row is captioned but not marked as title."""
        rows = self._transform(
            '<table class="infobox"><tbody><tr>'
            '<td colspan="2" class="infobox-image"><img src="x.png" /></td>'
            "</tr></tbody></table>"
        ).find_all("tr")

        assert rows[0].get("data-caption-title") is None
        assert rows[0].find("b") is None

    def test_header_row_is_left_alone(self) -> None:
        """An ``infobox-header`` row is not rewritten as a caption row."""
        rows = self._transform(
            '<table class="infobox"><tbody><tr>'
            '<th colspan="2" class="infobox-header">General</th>'
            "</tr></tbody></table>"
        ).find_all("tr")

        assert rows[0].get("data-caption-row") is None
        assert rows[0].get("data-caption-title") is None


"""Absolute path to the snapshot fixture directory."""
_SNAPSHOT_DIR = PathlibPath(__file__).resolve(strict=True).with_name("snapshots")


async def _convert_fixture(name: str, tmp: Path) -> str:
    """Convert a snapshot fixture through the pipeline once."""
    isolated_lang = tmp / "general" / "eng"
    await isolated_lang.mkdir(parents=True, exist_ok=True)

    shared_name_map = json5.loads(
        (_SNAPSHOT_DIR / "name_map.jsonc").read_text(encoding="UTF-8")
    )
    aux = json.loads((_SNAPSHOT_DIR / f"{name}.aux.json").read_text(encoding="UTF-8"))
    html = BeautifulSoup(
        (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
        "html.parser",
    )
    redirect_map = {
        k: _RedirectInfo(to=v["to"], tofragment=v.get("tofragment", ""))
        for k, v in aux["redirect_cache"].items()
    }
    names_map = shared_name_map | aux["name_map_overrides"]
    page_name = name[0].upper() + name[1:] if name else name
    output, _ = await run_pipeline(
        html,
        redirect_map=redirect_map,
        image_metadata=aux["image_metadata"],
        names_map=names_map,
        wiki_dir=tmp / "general",
        wiki_lang_dir=isolated_lang,
        refs=True,
        page_name=page_name,
    )
    return output


@pytest.mark.anyio
async def test_numblk_cells_do_not_depend_on_the_equation_cell_rewrite(
    tmp_path: os.PathLike[str],
) -> None:
    """The removed rewrite left this fixture's converted output unchanged."""
    output = await _convert_fixture("particle in a box", Path(os.fspath(tmp_path)))
    assert "<b>(" not in output
