"""Tests for ``LatexConverter``."""

from __future__ import annotations

import pytest
from bs4 import BeautifulSoup, Tag

from scripts.convert_wiki.latex import LatexConverter

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


def _soup(html: str) -> Tag:
    """Parse *html* and return its single root element."""
    root = BeautifulSoup(html, "html.parser").find(True)
    assert isinstance(root, Tag)
    return root


class TestSfrac:
    """Tests for both ``sfrac`` layouts."""

    def test_class_based_fraction(self) -> None:
        """``span.num`` and ``span.den`` become numerator and denominator."""
        ele = _soup(
            '<span class="sfrac"><span class="tion">'
            '<span class="num"><i>dq</i></span>'
            '<span class="den"><i>dt</i></span></span></span>'
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\frac{dq}{dt}"

    def test_class_based_fraction_nested_in_tion_wrapper(self) -> None:
        """The class-based layout survives its ``tion`` wrapper."""
        ele = _soup(
            '<span class="sfrac"><span class="num"><i>h</i></span>'
            '<span class="sr-only">per</span>'
            '<span class="den"><i>c</i></span></span>'
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\frac{h}{c}"

    def test_style_based_dot_accent(self) -> None:
        """A shrunk accent block over a base block is a dot accent."""
        ele = _soup(
            '<span class="sfrac nowrap"><span style="display: inline-block">'
            '<span style="display: block; line-height: 0.3; font-size: 70%">\u22c5</span>'
            '<span style="display: block; line-height: 0.3"><i>q</i></span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\dot{q}"

    def test_style_based_overline_accent(self) -> None:
        """A U+203E accent block over a base block is an overline."""
        ele = _soup(
            '<span class="sfrac nowrap"><span style="display: inline-block">'
            '<span style="display: block; line-height: 0.3; font-size: 70%">\u203e</span>'
            '<span style="display: block; line-height: 0.3"><i>x</i></span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\overline{x}"

    def test_style_based_macron_accent(self) -> None:
        """A U+00AF macron accent block over a base block is a bar."""
        ele = _soup(
            '<span class="sfrac nowrap"><span style="display: inline-block">'
            '<span style="display: block; line-height: 0.3; font-size: 70%">\u00af</span>'
            '<span style="display: block; line-height: 0.3"><i>x</i></span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\bar{x}"

    def test_style_based_fraction(self) -> None:
        """``0.3`` over ``0.7`` line-heights is a fraction."""
        ele = _soup(
            '<span class="sfrac nowrap"><span style="display: inline-block">'
            '<span style="display: block; line-height: 0.3"><i>dq</i></span>'
            '<span style="display: block; line-height: 0.7"><i>dt</i></span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex_sfrac(ele) == r"\frac{dq}{dt}"

    def test_unreadable_layout_raises(self) -> None:
        """An sfrac neither reading covers is a defect, not an empty fraction."""
        ele = _soup('<span class="sfrac"><i>q</i></span>')
        with pytest.raises(ValueError, match="unreadable sfrac layout"):
            LatexConverter.texhtml_to_latex_sfrac(ele)

    def test_sup_script_follows_accent(self) -> None:
        """A trailing superscript joins the accent in one LaTeX string."""
        ele = _soup(
            '<span class="texhtml"><span class="sfrac nowrap">'
            '<span style="display: inline-block">'
            '<span style="display: block; line-height: 0.3; font-size: 70%">\u22c5</span>'
            '<span style="display: block; line-height: 0.3"><i>q</i></span>'
            "</span></span><sup><i>i</i></sup></span>"
        )
        assert LatexConverter.texhtml_to_latex(ele) == r"\dot{q}^{i}"


class TestRadicals:
    """Tests for radical markup."""

    def test_radical_with_vinculum(self) -> None:
        """A ``border-top`` span after the root sign is the radicand."""
        ele = _soup(
            '<span class="texhtml"><span class="nowrap">'
            '<span typeof="mw:Entity">\u221a</span>'
            '<span style="border-top: 1px solid; padding: 0px 0.1em"><i>t</i></span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex(ele) == r"\sqrt{t}"

    def test_radicand_with_greek_and_slash(self) -> None:
        """A radicand keeps its whole group and maps unicode math letters."""
        ele = _soup(
            '<span class="texhtml"><span class="nowrap">'
            '<span typeof="mw:Entity">\u221a</span>'
            '<span style="border-top: 1px solid"><i>\u0127</i>/(<i>m\u03c9</i>)</span>'
            "</span></span>"
        )
        assert LatexConverter.texhtml_to_latex(ele) == r"\sqrt{\hbar/(m{\omega})}"


class TestMathLetterCommands:
    """Tests for unicode math letters without an ASCII spelling."""

    @pytest.mark.parametrize(
        ("text", "expected"),
        [("\u0127", r"\hbar"), ("\u210f", r"\hbar")],
    )
    def test_letters_map_to_commands(self, text: str, expected: str) -> None:
        """Both h-with-stroke spellings become ``\\hbar``."""
        assert LatexConverter._escape_latex_text(text) == expected


class TestOperatorNames:
    """Tests for operator names mapped to LaTeX commands."""

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("sin", r"\sin"),
            ("cos", r"\cos"),
            ("sinc", r"\operatorname{sinc}"),
            ("sgn", r"\operatorname{sgn}"),
            ("rect", r"\operatorname{rect}"),
        ],
    )
    def test_operator_names_map_to_commands(self, text: str, expected: str) -> None:
        """Names with a dedicated macro take it; the rest render upright."""
        assert LatexConverter._escape_latex_text(text) == expected

    @pytest.mark.parametrize(
        "text",
        ["asin", "cosine", "sink", "argument", "Mglcos"],
    )
    def test_non_operator_text_is_unchanged(self, text: str) -> None:
        """A name embedded in a longer word is left alone."""
        assert LatexConverter._escape_latex_text(text) == text

    def test_commanded_form_is_not_remapped(self) -> None:
        r"""An already-commanded ``\sin`` is escaped once, never remapped.

        The backslash still takes its escape, but the operator mapping must
        not fire on the name behind it, which would yield
        ``\textbackslash{}\sin``.
        """
        assert LatexConverter._escape_latex_text(r"\sin") == r"\backslash{}sin"


class TestLatexSpecials:
    """Tests for math-safe escaping of LaTeX special characters."""

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("\\", r"\backslash{}"),
            ("~", r"\sim{}"),
            ("a\\b", r"a\backslash{}b"),
            ("a~b", r"a\sim{}b"),
        ],
    )
    def test_math_safe_specials(self, text: str, expected: str) -> None:
        """Backslash and tilde render as math-safe commands."""
        assert LatexConverter._escape_latex_text(text) == expected


def _children(fragment: str) -> str:
    """Run the batch walker over a texhtml fragment."""
    root = BeautifulSoup(
        f'<span class="texhtml">{fragment}</span>', "html.parser"
    ).find("span")
    assert isinstance(root, Tag)
    return LatexConverter.texhtml_to_latex_children(root.children)


def test_word_joiner_is_stripped_not_the_whole_node() -> None:
    """A word joiner is dropped without discarding the node content."""
    assert _children("a\u2060b") == "ab"


def test_comment_does_not_leak_into_latex() -> None:
    """HTML comments are ignored by the batch walker."""
    assert _children("<!-- note -->2") == "2"


def _convert(html: str) -> str:
    """Convert one top-level texhtml span to LaTeX."""
    return LatexConverter.texhtml_to_latex(_soup(html))


def test_radical_index_survives_a_whitespace_sibling() -> None:
    """A whitespace-separated index before a radical is preserved."""
    html = '<span class="texhtml"><sup>4</sup> <span typeof="mw:Entity">\u221a</span><span style="border-top:1px solid">2</span></span>'
    assert "\\sqrt[4]{2}" in _convert(html)


def test_border_top_color_is_not_a_radical_marker() -> None:
    """A ``border-top-color`` style is not treated as a radical vinculum."""
    html = '<span class="texhtml"><span typeof="mw:Entity">\u221a</span><span style="border-top-color: red">2</span></span>'
    assert "\\sqrt" not in _convert(html)
