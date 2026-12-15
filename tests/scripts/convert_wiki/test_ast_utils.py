"""Tests for ``scripts.convert_wiki.ast_utils``.

Covers the live exported API:
* ``_MISTUNE_PARSER`` — basic parse sanity
* ``_walk_tokens`` — recursive traversal with optional filter
* ``_find_top_level_adjacent`` — adjacency detection
* ``_all_math_ranges`` — math span range finding
* ``_all_code_span_ranges`` — code span range finding
* ``_is_in_span`` — position-in-range check
* ``_find_table_blocks`` — pipe-table block range finding
* ``_replace_pipes_outside_math`` — pipe handling inside/outside math
* module surface — only the live API is exported
"""

from __future__ import annotations

from typing import Any

from scripts.convert_wiki import ast_utils
from scripts.convert_wiki.ast_utils import (
    _MISTUNE_PARSER,
    _all_code_span_ranges,
    _all_math_ranges,
    _find_table_blocks,
    _find_top_level_adjacent,
    _is_in_span,
    _replace_pipes_outside_math,
    _span_ranges,
    _split_block_math_range,
    _walk_tokens,
)


def _parse(text: str) -> list[dict[str, Any]]:
    """Parse *text* with ``_MISTUNE_PARSER``, returning only the token list.

    The return type of ``mistune.Markdown.parse`` is
    ``Union[str, List[Dict[str, Any]]]`` (the ``str`` variant is an error
    path).  This helper asserts we got a list so the type checker is
    satisfied.
    """
    tokens, _state = _MISTUNE_PARSER.parse(text)
    assert isinstance(tokens, list), f"expected list, got {type(tokens)}"
    return tokens


# =========================================================================
# _MISTUNE_PARSER — basic parse smoke tests
# =========================================================================


class TestMistuneParser:
    """Smoke tests for the shared parser."""

    def test_parse_plain_text(self) -> None:
        """Plain text parses to a non-empty token list."""
        tokens = _parse("hello world")
        assert isinstance(tokens, list)
        assert len(tokens) >= 1

    def test_parse_blockquote(self) -> None:
        """A blockquote parses with a ``block_quote`` token."""
        tokens = _parse("> quote\n>\n> more")
        types = [t["type"] for t in tokens]
        assert "block_quote" in types

    def test_parse_block_math(self) -> None:
        """Block math parses with a ``block_math`` token."""
        tokens = _parse("$$a = b$$")
        types = [t["type"] for t in tokens]
        assert "block_math" in types

    def test_parse_table(self) -> None:
        """A pipe table parses with a ``table`` token."""
        text = "|a|b|\n|-|-|\n|c|d|"
        tokens = _parse(text)
        types = [t["type"] for t in tokens]
        assert "table" in types

    def test_parse_blank_line(self) -> None:
        """Blank lines between blockquotes parse as ``blank_line`` tokens."""
        text = "> a\n\n> b"
        tokens = _parse(text)
        types = [t["type"] for t in tokens]
        assert "blank_line" in types


# =========================================================================
# _walk_tokens
# =========================================================================


class TestWalkTokens:
    """Tests for recursive token walking."""

    def test_flat_list(self) -> None:
        """Walks a flat token list including children."""
        tokens = [
            {"type": "paragraph", "children": [{"type": "text", "raw": "a"}]},
            {"type": "paragraph", "children": [{"type": "text", "raw": "b"}]},
        ]
        result = list(_walk_tokens(tokens))
        # Should yield 3 items: para(text(a)), text(a), para(text(b)), text(b)
        # Actually only 2 paragraphs + their children = 4 tokens
        assert len(result) == 4
        types = {t[0]["type"] for t in result}
        assert "paragraph" in types
        assert "text" in types

    def test_filter_type(self) -> None:
        """Filters walked tokens by token type."""
        tokens = [
            {"type": "paragraph", "children": [{"type": "text", "raw": "a"}]},
            {"type": "block_quote", "children": []},
        ]
        result = list(_walk_tokens(tokens, token_type="text"))
        assert len(result) == 1
        assert result[0][0]["type"] == "text"

    def test_depth_tracking(self) -> None:
        """Tracks the nesting depth of each walked token."""
        tokens = [
            {
                "type": "block_quote",
                "children": [
                    {
                        "type": "paragraph",
                        "children": [{"type": "text", "raw": "x"}],
                    }
                ],
            }
        ]
        result = list(_walk_tokens(tokens))
        for _token, depth, _parents in result:
            assert 0 <= depth <= 2

    def test_parents_tracking(self) -> None:
        """Tracks the parent chain of each walked token."""
        text = "> quoted"
        parsed_tokens = _parse(text)
        result = list(_walk_tokens(parsed_tokens, token_type="text"))
        assert len(result) == 1
        _token, _depth, parents = result[0]
        assert len(parents) >= 1
        # Innermost parent should be a paragraph
        assert parents[-1]["type"] == "paragraph"


# =========================================================================
# _find_top_level_adjacent
# =========================================================================


class TestFindTopLevelAdjacent:
    """Tests for adjacency detection."""

    def test_single_pair(self) -> None:
        """Finds a single pair of blockquotes separated by one blank line."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "blank_line"},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == [(0, 2)]

    def test_three_adjacent(self) -> None:
        """Finds both pairs among three adjacent blockquotes."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "blank_line"},
            {"type": "block_quote", "children": []},
            {"type": "blank_line"},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == [(0, 2), (2, 4)]

    def test_not_adjacent(self) -> None:
        """Blockquotes separated by a paragraph are not adjacent."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "paragraph", "children": []},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == []

    def test_single_target(self) -> None:
        """A lone blockquote with no partner yields no pairs."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "paragraph", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == []

    def test_empty(self) -> None:
        """An empty token list yields no pairs."""
        result = _find_top_level_adjacent([], "block_quote")
        assert result == []

    def test_no_targets(self) -> None:
        """No matching tokens yields no pairs."""
        tokens = [
            {"type": "paragraph", "children": []},
            {"type": "paragraph", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == []

    def test_ignore_multiple_blanks(self) -> None:
        """Multiple blank lines between blockquotes still count as adjacent."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "blank_line"},
            {"type": "blank_line"},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == [(0, 3)]

    def test_adjacent_without_separator(self) -> None:
        """Blockquotes directly adjacent (no blank_line)."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert result == [(0, 1)]

    def test_custom_ignore_types(self) -> None:
        """A custom ``ignore_types`` set keeps blockquotes adjacent."""
        tokens = [
            {"type": "block_quote", "children": []},
            {"type": "thematic_break"},
            {"type": "block_quote", "children": []},
        ]
        result = _find_top_level_adjacent(
            tokens, "block_quote", ignore_types=frozenset({"thematic_break"})
        )
        assert result == [(0, 2)]

    def test_with_real_parsed_text_two_blockquotes(self) -> None:
        """Two real parsed blockquotes yield one adjacency pair."""
        text = "> First\n\n> Second"
        tokens = _parse(text)
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert len(result) == 1
        assert result[0] == (0, 2)

    def test_with_real_parsed_text_three_blockquotes(self) -> None:
        """Three real parsed blockquotes yield two adjacency pairs."""
        text = "> A\n\n> B\n\n> C"
        tokens = _parse(text)
        result = _find_top_level_adjacent(tokens, "block_quote")
        assert len(result) == 2  # (0,2) and (2,4)


# =========================================================================
# Edge cases and integration
# =========================================================================


class TestEdgeCases:
    """Corner cases across the live API."""

    def test_walk_tokens_with_real_markdown(self) -> None:
        """Walks real Markdown and finds the expected token types."""
        text = "> **bold quote** and `code`"
        tokens = _parse(text)
        all_tokens = list(_walk_tokens(tokens))
        types = [t[0]["type"] for t in all_tokens]
        assert "block_quote" in types
        assert "strong" in types
        assert "text" in types


# =========================================================================
# _all_math_ranges
# =========================================================================


class TestAllMathRanges:
    """Tests for math span range finding."""

    def test_multiple_inline_math(self) -> None:
        """Finds one range per inline math expression."""
        result = _all_math_ranges("$a$ and $b$ and $c$")
        assert len(result) == 3

    def test_two_block_math_cells_split(self) -> None:
        """``$$a$$ | $$b$$`` yields two ranges, not one spanning the cell boundary.

        mistune reads the pair as a single block-math token, so a pipe-table
        cell boundary between them would otherwise be treated as math.
        """
        text = " $$a$$ | $$b$$ "
        start, end = text.index("a"), text.index("b") + 1

        assert _all_math_ranges(text) == [(start, start + 1), (end - 1, end)]

    def test_single_block_math_keeps_its_pipes(self) -> None:
        """A lone ``$$a \\lvert b \\rvert$$`` span still covers its own pipes."""
        text = " $$\\lvert b \\rvert$$ "
        ((start, end),) = _all_math_ranges(text)

        assert text[start:end] == "\\lvert b \\rvert"

    def test_parse_error(self) -> None:
        """Malformed input that fails parsing yields no ranges."""
        # Extremely malformed input that causes parse to return a string
        result = _all_math_ranges("\x00")
        assert result == []


# =========================================================================
# _all_code_span_ranges
# =========================================================================


class TestAllCodeSpanRanges:
    """Tests for code span range finding."""

    def test_single_code_span(self) -> None:
        """Finds the range of a single code span."""
        text = "text `code` more"
        result = _all_code_span_ranges(text)
        assert len(result) == 1
        start, end = result[0]
        assert text[start:end] == "code"

    def test_multiple_code_spans(self) -> None:
        """Finds one range per code span."""
        result = _all_code_span_ranges("`a` and `b` and `c`")
        assert len(result) == 3

    def test_code_span_with_backticks(self) -> None:
        """Finds the range of a code span containing backticks."""
        text = "`` `code` ``"
        result = _all_code_span_ranges(text)
        assert len(result) == 1
        start, end = result[0]
        assert "`code`" in text[start:end]

    def test_parse_error(self) -> None:
        """Malformed input that fails parsing yields no ranges."""
        result = _all_code_span_ranges("\x00")
        assert result == []


# =========================================================================
# _is_in_span
# =========================================================================


class TestIsInSpan:
    """Tests for position-in-range checking."""

    def test_position_inside(self) -> None:
        """A position inside a range is in the span."""
        assert _is_in_span(5, [(0, 10)])

    def test_position_before(self) -> None:
        """A position before all ranges is not in the span."""
        assert not _is_in_span(0, [(5, 10)])

    def test_position_after(self) -> None:
        """A position after all ranges is not in the span."""
        assert not _is_in_span(15, [(5, 10)])

    def test_multiple_ranges_middle(self) -> None:
        """A position inside one of several ranges is in the span."""
        assert _is_in_span(12, [(0, 5), (10, 20)])

    def test_multiple_ranges_none(self) -> None:
        """A position outside all ranges is not in the span."""
        assert not _is_in_span(7, [(0, 5), (10, 20)])

    def test_empty_ranges(self) -> None:
        """An empty range list means no position is in the span."""
        assert not _is_in_span(5, [])

    def test_boundary_start(self) -> None:
        """A position at a range start is in the span."""
        assert _is_in_span(0, [(0, 10)])

    def test_boundary_end_exclusive(self) -> None:
        """A position at the exclusive range end is not in the span."""
        assert not _is_in_span(10, [(0, 10)])


# =========================================================================
# _find_table_blocks
# =========================================================================


class TestFindTableBlocks:
    """Tests for pipe-table block range finding via mistune AST."""

    def test_no_tables(self) -> None:
        """Text without pipe tables yields no table blocks."""
        assert _find_table_blocks("plain text\n\nno pipes") == []

    def test_simple_table(self) -> None:
        """A lone table spans the entire text."""
        text = "| a | b |\n|---|---|\n| 1 | 2 |"
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        # The single table should span the entire text since there are no
        # adjacent non-table tokens with reconstructable raws.
        assert start == 0
        assert end == len(text)

    def test_table_surrounded_by_text(self) -> None:
        """A table between paragraphs spans only the table content."""
        text = "before\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\nafter"
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        # The table block starts after the "before" paragraph and ends
        # before the "after" paragraph.
        assert start > 0
        assert end < len(text)
        # The block contains actual table content.
        assert "a | b" in text[start:end]
        assert "after" not in text[start:end]

    def test_multiple_tables(self) -> None:
        """Each table token yields an in-bounds block range."""
        text = "| a | b |\n|---|---|\n| 1 | 2 |\n\n| x | y |\n|---|---|\n| 3 | 4 |"
        result = _find_table_blocks(text)
        # One block per table token in the AST. When no reconstructable
        # non-table tokens exist between adjacent tables, the ranges
        # collapse to identical values — this is a known limitation.
        assert len(result) == 2
        # Each block should be within bounds.
        for start, end in result:
            assert 0 <= start <= end <= len(text)

    def test_table_with_inline_math(self) -> None:
        """A table with inline math spans the entire text."""
        text = "| $x$ | $y$ |\n|---|---|\n| 1 | 2 |"
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        # The whole input is the table.
        assert start == 0
        assert end == len(text)

    def test_table_with_block_math(self) -> None:
        """Block math inside cells prevents table parsing."""
        text = "| $$a = b$$ | c |\n|---|---|---|\n| 1 | 2 |"
        result = _find_table_blocks(text)
        # Mistune does not parse `$$` inside a table cell as a table;
        # it treats the entire input as a paragraph.
        assert result == []

    def test_table_with_code_spans(self) -> None:
        """Code spans containing pipes prevent table parsing."""
        text = "| `a|b` | c |\n|---|---|\n| 1 | 2 |"
        result = _find_table_blocks(text)
        # Mistune does not parse pipes inside backtick code spans as
        # table column separators; it treats the input as a paragraph.
        assert result == []

    def test_table_at_start(self) -> None:
        """A table at the start does not include trailing text."""
        text = "| a | b |\n|---|---|\n| 1 | 2 |\n\nafter"
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        # Table starts at position 0 since there's no preceding text.
        assert start == 0
        # The block does not include the trailing "after" paragraph.
        assert "after" not in text[start:end]
        assert end < len(text)

    def test_table_at_end(self) -> None:
        """A table at the end does not include preceding text."""
        text = "before\n\n| a | b |\n|---|---|\n| 1 | 2 |"
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        # Table block ends at the end of the text.
        assert start > 0
        assert end == len(text)
        assert "before" not in text[start:end]

    def test_table_followed_by_image_only_paragraph(self) -> None:
        """An image-only paragraph after a table must not collapse its range.

        Mistune reconstructs an image-only paragraph's raw as an empty
        string, and ``str.find("", pos)`` matches at ``pos``, which ended
        the table block before the table itself.
        """
        text = (
            "## external links\n\n"
            "- gcd\\(x,y\\) = y function graph: "
            "[https://example.com](https://example.com)\n\n"
            "|  | b |\n| --: | --- |\n| c | d |\n\n"
            "![](https://example.com/x.png)"
        )
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        assert "| c | d |" in text[start:end]

    def test_table_with_adjacent_tables_no_separator(self) -> None:
        """Adjacent tables without separators yield in-bounds ranges."""
        text = "| a | b |\n|---|---|\n| 1 | 2 |\n\n| c | d |\n|---|---|\n| 3 | 4 |"
        result = _find_table_blocks(text)
        # Two table tokens exist but both get the same inferred range
        # because no reconstructable non-table tokens sit between them.
        # This is a known limitation handled at the call site by the
        # dedup guard in ``_reformat_table``.
        assert len(result) == 2
        for start, end in result:
            assert 0 <= start <= end <= len(text)

    def test_table_inside_fenced_code_block_ignored(self) -> None:
        """Pipe-table lines inside a fenced code block are not table blocks."""
        text = "```\n| a | b |\n|---|---|\n| 1 | 2 |\n```\n"
        assert _find_table_blocks(text) == []

    def test_table_after_ambiguous_duplicate_text(self) -> None:
        """A real pipe table is found even when earlier text repeats tokens."""
        text = (
            "## filters\n\n"
            "after\n\n"
            "## filters\n\n"
            "|  |  |\n"
            "| --- | --- |\n"
            "| a | b |\n\n"
            "after\n"
        )
        result = _find_table_blocks(text)
        assert len(result) == 1
        start, end = result[0]
        assert "| a | b |" in text[start:end]
        assert "after" not in text[start:end]


class TestSpanScanners:
    """Parameterised span scanner equivalence."""

    def test_span_scanners_agree_with_the_parameterised_call(self) -> None:
        """Both public scanners are the one parameterised implementation."""
        text = "a $x$ b `code` c $$y$$"

        assert _all_math_ranges(text) == _span_ranges(
            text, frozenset({"inline_math", "block_math"}), _split_block_math_range
        )
        assert _all_code_span_ranges(text) == _span_ranges(
            text, frozenset({"codespan"}), None
        )


# =========================================================================
# _replace_pipes_outside_math
# =========================================================================


class TestReplacePipesOutsideMath:
    """Tests for ``_replace_pipes_outside_math`` pipe escaping.

    Pipes outside math blocks are replaced with ``&#124;``.  Pipes inside
    math blocks (``$...$`` or ``$$...$$``) are replaced with ``\\vert``.
    Already-escaped ``\\|`` inside math is preserved.
    """

    def test_pipe_inside_inline_math(self) -> None:
        """Pipes inside $...$ → replaced with \\vert."""
        assert _replace_pipes_outside_math("$a|b$") == "$a\\vert b$"

    def test_pipe_inside_display_math(self) -> None:
        """Pipes inside $$...$$ → replaced with \\vert."""
        assert _replace_pipes_outside_math("$$a|b$$") == "$$a\\vert b$$"

    def test_mixed_inside_and_outside_math(self) -> None:
        """Pipes both in and out of math → correct replacement in each."""
        result = _replace_pipes_outside_math("a | $b|c$ | d")
        assert result == "a &#124; $b\\vert c$ &#124; d"

    def test_multiple_math_blocks(self) -> None:
        """Multiple math segments → each handled independently."""
        result = _replace_pipes_outside_math("$a|b$ | $c|d$")
        assert result == "$a\\vert b$ &#124; $c\\vert d$"

    def test_mixed_inline_and_display_math(self) -> None:
        """Both inline and display math in one string."""
        result = _replace_pipes_outside_math("$a|b$ | $$c|d$$")
        assert result == "$a\\vert b$ &#124; $$c\\vert d$$"

    def test_empty_math_block(self) -> None:
        """Empty math $...$ should not crash."""
        assert _replace_pipes_outside_math("$ $") == "$ $"

    def test_pipe_before_math(self) -> None:
        """Pipe before a math block."""
        result = _replace_pipes_outside_math("| $x$")
        assert result == "&#124; $x$"

    def test_pipe_after_math(self) -> None:
        """Pipe after a math block."""
        result = _replace_pipes_outside_math("$x$ |")
        assert result == "$x$ &#124;"

    def test_no_text_around_math(self) -> None:
        """Math block alone with pipe markers."""
        result = _replace_pipes_outside_math("$x$|$y$")
        assert result == "$x$&#124;$y$"

    def test_adjacent_math_blocks(self) -> None:
        """Adjacent math blocks: pipes between them handled correctly."""
        result = _replace_pipes_outside_math("$a|b$$c|d$")
        assert result == "$a\\vert b$$c\\vert d$"

    def test_mixed_pipe_characters(self) -> None:
        """Mix of backslash+pipe and pipe in math.

        Note: backslash is not a regex escape here - the ``|`` before math is
        treated as a literal pipe and replaced with ``&#124;``.
        """
        result = _replace_pipes_outside_math(r"\| $a|b$")
        assert result == "&#124; $a\\vert b$"

    def test_math_with_adjacent_text(self) -> None:
        """Math block adjacent to text with pipe."""
        result = _replace_pipes_outside_math("text$|x|$more")
        assert result == "text$\\vert x\\vert $more"

    def test_pipes_outside_with_math(self) -> None:
        """Pipes in non-math portions should become ``&#124;`` even when math is present."""
        result = _replace_pipes_outside_math("$a$ | $b$")
        assert result == "$a$ &#124; $b$"

    def test_bare_pipe_in_display_math(self) -> None:
        """Bare ``|`` inside ``$$…$$`` should become ``\\vert``."""
        result = _replace_pipes_outside_math("$$x|y$$")
        assert result == r"$$x\vert y$$"

    def test_escaped_pipe_preserved_in_display_math(self) -> None:
        """``\\|`` inside ``$$…$$`` should be preserved unchanged."""
        result = _replace_pipes_outside_math(r"$$\|x\|$$")
        assert result == r"$$\|x\|$$"

    def test_escaped_pipe_preserved_in_inline_math(self) -> None:
        """``\\|`` inside ``$…$`` should be preserved unchanged."""
        result = _replace_pipes_outside_math(r"$\|x\|$")
        assert result == r"$\|x\|$"

    def test_mixed_inside_outside(self) -> None:
        """Pipes outside become ``&#124;``, pipes inside become ``\\vert``."""
        result = _replace_pipes_outside_math(r"$\vert x\vert$ | text | $y|z$")
        assert result == r"$\vert x\vert$ &#124; text &#124; $y\vert z$"

    def test_multiple_math_blocks_with_plain_text(self) -> None:
        """Multiple math blocks should each get pipe replacement."""
        result = _replace_pipes_outside_math("$a|b$ plain $c|d$")
        assert result == r"$a\vert b$ plain $c\vert d$"


# =========================================================================
# Module surface — the live public API
# =========================================================================


class TestModuleSurface:
    """The module surface exposes only the live API."""

    def test_module_surface_is_the_live_api(self) -> None:
        """``__all__`` contains live names only — no dead token-range chain names."""

        live = {
            "_MISTUNE_PARSER",
            "_walk_tokens",
            "_find_top_level_adjacent",
            "_replace_pipes_outside_math",
            "_all_math_ranges",
            "_all_code_span_ranges",
            "_span_ranges",
            "_is_in_span",
            "_find_table_blocks",
            "_find_link_destination_ranges",
            "_collect_md_link_urls",
            "_split_block_math_range",
            "_parse_inline_link_destination",
        }
        dead = {
            "_TEXT_BLOCK_TYPES",
            "_reconstruct_token_raw",
            "_find_token_range",
            "_advance_to_next",
            "_inject_after_token",
            "_is_in_math_span",
            "_is_in_code_span",
        }
        assert set(ast_utils.__all__) == live
        assert not dead.intersection(ast_utils.__all__)
        assert not dead.intersection(dir(ast_utils))


"""Public API of this test module (empty)."""
__all__ = ()
