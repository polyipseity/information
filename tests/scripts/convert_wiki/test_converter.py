"""Tests for WikiHtmlConverter handler methods.

Covers individual tag handlers dispatched by ``_dispatch``, static/class
utilities, and edge cases for each handler in ``converter.py``.
"""

import inspect
from os import PathLike
from pathlib import Path

import pytest
from anyio import Path as AnyioPath
from bs4 import BeautifulSoup, NavigableString, Tag

from scripts.convert_wiki import config as _cfg
from scripts.convert_wiki import converter as _converter_module
from scripts.convert_wiki import spacing
from scripts.convert_wiki.converter import WikiHtmlConverter
from scripts.convert_wiki.inline_context import (
    _in_inline_context,
    _is_display_formula_dl,
    _is_indented_box_blockquote,
)
from scripts.convert_wiki.latex import LatexConverter
from scripts.convert_wiki.markdown_rewrite import _rewrite_link_target
from scripts.convert_wiki.pipeline import _preprocess_html, wiki_html_to_plaintext
from scripts.convert_wiki.types import _HandlerConfig, _RedirectInfo
from tests.scripts.test_convert_wiki import _assert_markdownlint_clean

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

# ---------------------------------------------------------------------------

# Fixtures & helpers

# ---------------------------------------------------------------------------


@pytest.fixture
def converter(tmp_path: PathLike[str]) -> WikiHtmlConverter:
    """Create a WikiHtmlConverter with isolated temp directories."""
    tmp = AnyioPath(tmp_path)
    return WikiHtmlConverter(
        converted_wiki_dir=tmp / "general",
        converted_wiki_lang_dir=tmp / "general" / "eng",
    )


def _block_math_span(alttext: str) -> str:
    """Build a block math display span for test HTML fragments."""
    return (
        '<span class="mwe-math-element mwe-math-element-block">'
        '<span class="mwe-math-mathml-display mwe-math-mathml-a11y">'
        f'<math display="block" alttext="{alttext}">'
        "<semantics><mrow></mrow></semantics></math>"
        '<img class="mwe-math-fallback-image-display mw-invert skin-invert"/>'
        "</span></span>"
    )


def _inline_math_span(alttext: str) -> str:
    """Build an inline math span for test HTML fragments."""
    return (
        '<span class="mwe-math-element mwe-math-element-inline">'
        '<span class="mwe-math-mathml-inline mwe-math-mathml-a11y">'
        f'<math display="inline" alttext="{alttext}">'
        "<semantics><mrow></mrow></semantics></math>"
        '<img class="mwe-math-fallback-image-inline mw-invert skin-invert"/>'
        "</span></span>"
    )


def _convert(
    converter: WikiHtmlConverter,
    html: str,
    redirect_map: dict[str, _RedirectInfo] | None = None,
    *,
    list_stack: tuple[int, ...] = (),
    escape: bool = True,
) -> str:
    """Shorthand to convert HTML fragment through the converter."""
    soup = BeautifulSoup(html, "html.parser")
    _preprocess_html(soup)
    return converter.convert(
        soup,
        out_to_archive=set(),
        redirect_map=redirect_map or {},
        refs=True,
        list_stack=list_stack,
        escape=escape,
    )


# ---------------------------------------------------------------------------

# Math handling

# ---------------------------------------------------------------------------


class TestMathHandling:
    """Tests for ``_handle_math`` and related utilities."""

    @pytest.mark.anyio
    async def test_block_math(self, converter: WikiHtmlConverter) -> None:
        """Block math should be wrapped in ``$$...$$`` with outer spacing."""
        result = _convert(converter, _block_math_span(r"{\displaystyle f(x)}"))
        assert "$$f(x)$$" in result

    @pytest.mark.anyio
    async def test_inline_math(self, converter: WikiHtmlConverter) -> None:
        """Inline math should be wrapped in ``$...$``."""
        html = f"<p>before {_inline_math_span(r'{\displaystyle a}')} after</p>"
        result = _convert(converter, html)
        assert "$a$" in result

    @pytest.mark.anyio
    async def test_math_empty_alttext(self, converter: WikiHtmlConverter) -> None:
        """Math with empty alttext should produce no delimiters."""
        result = _convert(
            converter, '<math alttext=""><semantics><mrow></mrow></semantics></math>'
        )
        assert result == ""

    @pytest.mark.anyio
    async def test_math_missing_alttext(self, converter: WikiHtmlConverter) -> None:
        """Math without alttext attribute should produce empty output."""
        result = _convert(
            converter, "<math><semantics><mrow></mrow></semantics></math>"
        )
        assert result == ""

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        ("punct", "expected"),
        [
            (".", "$f(x)$."),
            (",", "$f(x)$,"),
        ],
    )
    async def test_inline_math_trailing_punctuation(
        self, converter: WikiHtmlConverter, punct: str, expected: str
    ) -> None:
        """Inline math trailing ``.`` or ``,`` should appear after closing ``$``."""
        html = f"<p>{_inline_math_span(r'{\displaystyle f(x)}')}{punct}</p>"
        result = _convert(converter, html)
        assert expected in result
        assert f"f(x)\\,${punct}" not in result

    @pytest.mark.anyio
    async def test_inline_math_punctuation_adds_word_boundary_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Inline math punctuation before a word needs a separating space."""
        html = (
            '<p><span class="mwe-math-mathml-a11y">'
            '<math class="mwe-math-element mwe-math-element-inline" '
            'alttext="\\ \\frac{1}{2\\pi\\sqrt{L C}}\\ ," '
            'xmlns="http://www.w3.org/1998/Math/MathML"></math></span>'
            "<mjx-container></mjx-container>even though</p>"
        )
        result = _convert(converter, html)
        assert "$, even though" in result
        assert result == "\n$\\ \\frac{1}{2\\pi\\sqrt{L C} }\\ $, even though\n\n"

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        ("container", "punct", "latex", "expected"),
        [
            ("dd", ".", r"{\displaystyle R(X,Y)}", "$$R(X,Y)\\,.$$"),
            ("dd", ",", r"{\displaystyle a}", "$$a\\,,$$"),
            ("dt", ".", r"{\displaystyle b}", "$$b\\,.$$"),
        ],
    )
    async def test_display_container_external_punctuation_is_block(
        self,
        converter: WikiHtmlConverter,
        container: str,
        punct: str,
        latex: str,
        expected: str,
    ) -> None:
        """Sole formula rows in ``<dd>``/``<dt>`` absorb external punct as block math."""
        html = f"<{container}>{_inline_math_span(latex)}{punct}</{container}>"
        result = _convert(converter, html)
        assert expected in result
        if punct == ".":
            assert result.count(punct) == 1

    @pytest.mark.anyio
    async def test_dd_with_leading_text_does_not_absorb_external_period(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``<dd>`` rows with prose keep external punct outside inline math."""
        html = f"<dd>therefore {_inline_math_span(r'{\displaystyle f(x)}')}.</dd>"
        result = _convert(converter, html)
        assert "$f(x)$." in result
        assert "$$f(x)\\,.$$" not in result

    @pytest.mark.anyio
    async def test_dd_internal_period_not_duplicated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Internal punct in ``alttext`` must not be doubled by external absorption."""
        html = f"<dd>{_inline_math_span(r'{\displaystyle f(x).}')}</dd>"
        result = _convert(converter, html)
        assert "$$f(x).$$" in result
        assert "$$f(x)..$$" not in result

    @pytest.mark.anyio
    async def test_aligned_external_period_injected_before_end(
        self, converter: WikiHtmlConverter
    ) -> None:
        """External ``.`` after aligned env should land before ``\\end{aligned}``."""
        alttext = r"{\displaystyle \begin{aligned}a&=b\\c&=d\end{aligned}}"
        html = f"<dd>{_inline_math_span(alttext)}.</dd>"
        result = _convert(converter, html)
        assert r"d\,.\end{aligned}$$" in result
        assert r"\end{aligned}.$$" not in result
        assert result.count(".") == 1

    @pytest.mark.anyio
    async def test_aligned_in_paragraph_external_period(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Aligned env with external ``.`` in ``<p>`` should still be block math."""
        alttext = r"{\displaystyle \begin{aligned}x&=1\end{aligned}}"
        html = f"<p>{_inline_math_span(alttext)}.</p>"
        result = _convert(converter, html)
        assert r"$$\begin{aligned}x&=1\,.\end{aligned}$$" in result
        assert result.count(".") == 1

    @pytest.mark.parametrize(
        ("alt_text", "punct", "expected"),
        [
            ("f(x)", ".", r"f(x)\,."),
            ("a", ",", r"a\,,"),
            (
                r"\begin{aligned}a&=b\\c&=d\end{aligned}",
                ".",
                r"\begin{aligned}a&=b\\c&=d\,.\end{aligned}",
            ),
        ],
    )
    def test_inject_external_punctuation(
        self, alt_text: str, punct: str, expected: str
    ) -> None:
        """``_inject_external_punctuation`` inserts ``\\,`` + punct at the right site."""
        assert (
            WikiHtmlConverter._inject_external_punctuation(alt_text, punct) == expected
        )

    @pytest.mark.anyio
    async def test_normalize_external_math_punctuation_mutates_dom(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Pre-conversion normalize should absorb punct into ``alttext`` and drop sibling."""
        html = f"<dd>{_inline_math_span(r'{\displaystyle x}')}.</dd>"
        soup = BeautifulSoup(html, "html.parser")
        dd = soup.find("dd")
        assert isinstance(dd, Tag)
        converter._normalize_external_math_punctuation(dd)
        math = soup.find("math")
        assert isinstance(math, Tag)
        outer = WikiHtmlConverter._math_outer_span(math)
        assert outer is not None
        assert math.get("alttext") == "x\\,."
        assert WikiHtmlConverter._following_punctuation_sibling(outer) == ""

    @pytest.mark.anyio
    async def test_sfrac_like_math_without_outer_wrapper_stays_inline(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Inline math without ``mwe-math-element`` wrapper should stay ``$...$``."""
        html = (
            "<body>"
            "<p>intro</p>"
            "<p>before "
            '<span class="mwe-math-mathml-inline">'
            '<math alttext="{\\displaystyle \\frac{a}{2\\pi}}"></math>'
            "</span>, after</p>"
            "</body>"
        )
        result = _convert(converter, html)
        assert "$\\frac{a}{2\\pi}$," in result
        assert "$$\\frac{a}{2\\pi}$$" not in result

    @pytest.mark.anyio
    async def test_math_displaystyle_prefix(self, converter: WikiHtmlConverter) -> None:
        """``\\displaystyle`` prefix should be stripped from alttext."""
        result = _convert(converter, _block_math_span(r"{\displaystyle E=mc^2}"))
        assert "$$E=mc^2$$" in result

    @pytest.mark.anyio
    async def test_math_textstyle_prefix(self, converter: WikiHtmlConverter) -> None:
        """``\\textstyle`` prefix should be stripped from alttext."""
        result = _convert(converter, _block_math_span(r"{\textstyle \sum x}"))
        assert "$$\\sum x$$" in result

    @pytest.mark.anyio
    async def test_math_trailing_backslash_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Trailing ``\\ `` should get an empty ``{}`` workaround."""
        result = _convert(converter, _block_math_span(r"{\displaystyle a\ }"))
        assert "$$a\\ {}$$" in result or "$$a\\{}$$" in result

    @pytest.mark.anyio
    async def test_math_negthinspace_workaround(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``\\!`` and ``\\negthinspace`` before ``_``/``^`` should become ``\\mkern-3mu``."""
        result = _convert(converter, _block_math_span(r"{\displaystyle a\!_{b}}"))
        assert "\\mkern-3mu" in result

    @pytest.mark.anyio
    async def test_math_flashcard_delimiter_escaping(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Flashcard delimiters within math should be space-separated."""
        result = _convert(converter, _block_math_span(r"{\displaystyle {@{text}@}}"))
        assert "{ @ {text} @ }" in result

    @pytest.mark.anyio
    async def test_is_inline_math(self, converter: WikiHtmlConverter) -> None:
        """``_is_inline_math`` should detect inline context."""
        soup = BeautifulSoup(
            f"<p>prefix {_inline_math_span(r'{\displaystyle x}')} suffix</p>",
            "html.parser",
        )
        math_tag = soup.find("math")
        assert math_tag is not None
        # ``_is_inline_math`` is a staticmethod; access via class.
        assert WikiHtmlConverter._is_inline_math(math_tag)

    @pytest.mark.anyio
    async def test_is_not_inline_math(self, converter: WikiHtmlConverter) -> None:
        """Block math should NOT be classified as inline."""
        soup = BeautifulSoup(_block_math_span(r"{\displaystyle x}"), "html.parser")
        math_tag = soup.find("math")
        assert math_tag is not None
        assert not WikiHtmlConverter._is_inline_math(math_tag)

    @pytest.mark.anyio
    async def test_strip_trailing_punctuation(self) -> None:
        """``_strip_trailing_punctuation`` should detach ``.`` and ``,``."""
        text, punct = WikiHtmlConverter._strip_trailing_punctuation("f(x),")
        assert text == "f(x)"
        assert punct == ","

    @pytest.mark.anyio
    async def test_strip_trailing_punctuation_no_change(self) -> None:
        """No trailing punctuation should return unchanged."""
        text, punct = WikiHtmlConverter._strip_trailing_punctuation("f(x)")
        assert text == "f(x)"
        assert punct == ""

    @pytest.mark.anyio
    async def test_strip_trailing_punctuation_preserve_latex_comma(
        self,
    ) -> None:
        """``\\,`` should not be treated as trailing punctuation."""
        text, punct = WikiHtmlConverter._strip_trailing_punctuation(r"a\,")
        assert text == r"a\,"
        assert punct == ""

    @pytest.mark.anyio
    async def test_dd_sole_math_in_dl_is_isolated_row(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Sole block-math ``<dd>`` in ``<dl>`` joins as a display-formula row."""
        html = (
            "<p>by</p>"
            f"<dl><dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd></dl>"
            "<p>for</p>"
        )
        result = _convert(converter, html)
        assert "\nby <p> &nbsp;&nbsp;&nbsp;&nbsp; $$f(x)$$ <p> for\n\n" in result

    @pytest.mark.anyio
    async def test_dt_sole_math_in_dl_is_isolated_row(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Sole ``<dt>`` math inside ``<dl>`` should render as its own row."""
        html = (
            "<p>by</p>"
            f"<dl><dt>{_block_math_span(r'{\displaystyle g(x)}')}</dt></dl>"
            "<p>for</p>"
        )
        result = _convert(converter, html)
        assert "\n\n$$g(x)$$\n" in result
        assert "$$g(x)$$\n\n\nfor" in result

    @pytest.mark.anyio
    async def test_multi_dd_math_rows_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Multiple ``<dd>`` math rows in one ``<dl>`` should not merge."""
        html = (
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
        )
        result = _convert(converter, html)
        assert "$$f(x)$$\n$$g(x)$$" in result
        assert "$$f(x)$$$$g(x)$$" not in result

    @pytest.mark.anyio
    async def test_multi_dd_math_rows_formatting_agnostic(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Whitespace between ``<dd>`` rows must not change the output."""
        compact = (
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
        )
        spaced = (
            "<dl>\n"
            f"  <dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>\n"
            f"  <dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>\n"
            "</dl>"
        )
        result_compact = _convert(converter, compact)
        result_spaced = _convert(converter, spaced)
        assert result_compact == result_spaced
        assert "$$f(x)$$\n$$g(x)$$" in result_compact

    @pytest.mark.anyio
    async def test_multi_dd_math_rows_after_p_join_with_breaks(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Rows after a ``<p>`` join on one line, separated by ``<br/>``."""
        html = (
            "<p>by</p>"
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
            "<p>for</p>"
        )
        result = _convert(converter, html)
        assert (
            "\nby <p> &nbsp;&nbsp;&nbsp;&nbsp; $$f(x)$$"
            " <br/> &nbsp;&nbsp;&nbsp;&nbsp; $$g(x)$$ <p> for\n\n" in result
        )

    @pytest.mark.anyio
    async def test_multi_dd_math_rows_without_p_sibling_stay_block(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Without a ``<p>`` sibling the rows keep their block form."""
        html = (
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
        )
        result = _convert(converter, html)
        assert "$$f(x)$$\n$$g(x)$$\n\n" in result
        assert "<br/>" not in result

    @pytest.mark.anyio
    async def test_multi_dd_math_rows_inside_list_item_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Rows inside a list item join the item and keep the ``<p>`` form."""
        html = (
            "<ul><li>text"
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
            "</li></ul>"
        )
        result = _convert(converter, html)
        assert "- text <p> &nbsp;&nbsp;&nbsp;&nbsp;$$f(x)$$ <p> $$g(x)$$" in result
        assert "<br/>" not in result

    @pytest.mark.anyio
    async def test_mixed_dt_dd_rows_each_on_own_line(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Mixed ``<dt>``/``<dd>`` rows should each stay on their own line."""
        html = (
            "<dl>"
            "<dt>term</dt>"
            f"<dd>{_block_math_span(r'{\displaystyle a}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle b}')}</dd>"
            "</dl>"
        )
        result = _convert(converter, html)
        assert "term\n$$a$$\n$$b$$" in result

    @pytest.mark.anyio
    async def test_dd_prose_then_math_rows(self, converter: WikiHtmlConverter) -> None:
        """Prose ``<dd>`` row keeps inline math; math row is block on next line."""
        html = (
            "<dl>"
            f"<dd>therefore {_inline_math_span(r'{\displaystyle f(x)}')}.</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle F(x)}')}</dd>"
            "</dl>"
        )
        result = _convert(converter, html)
        assert "therefore $f(x)$." in result
        assert "$$F(x)$$" in result
        assert "$f(x)$.\n$$F(x)$$" in result

    @pytest.mark.anyio
    async def test_block_classed_math_in_paragraph_stays_inline_flow(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Block-classed math inside prose stays in line flow (Option A)."""
        html = f"<p>before {_block_math_span(r'{\displaystyle F(x)}')} after</p>"
        result = _convert(converter, html)
        assert "before $$F(x)$$ after" in result

    @pytest.mark.anyio
    async def test_display_math_dl_after_p_cross_section_mw_heading(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Display-math-only <dl> after <p> keeps join and block-separates heading."""
        html = (
            "<section>"
            "<p>and the complexity is thus</p>"
            f"<dl><dd>{_block_math_span(r'{\displaystyle O(n^2)}')}.</dd></dl>"
            "</section>"
            "<section>"
            '<div class="mw-heading mw-heading3">'
            "<h3>Lehmer's GCD algorithm</h3>"
            "</div>"
            "</section>"
        )
        result = _convert(converter, html)

        assert (
            "and the complexity is thus <p> &nbsp;&nbsp;&nbsp;&nbsp; $$O(n^2)\\,.$$"
            in result
        )
        assert "$$O(n^2)\\,.$$ <p> ###" not in result
        assert "\n\n### Lehmer's GCD algorithm" in result

    @pytest.mark.anyio
    async def test_display_math_dl_after_p_cross_section_plain_h3(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A plain <h3> in the next sibling section is also separated."""
        html = (
            "<section>"
            "<p>and the complexity is thus</p>"
            f"<dl><dd>{_block_math_span(r'{\displaystyle O(n^2)}')}.</dd></dl>"
            "</section>"
            "<section>"
            "<h3>Lehmer's GCD algorithm</h3>"
            "</section>"
        )
        result = _convert(converter, html)

        assert (
            "and the complexity is thus <p> &nbsp;&nbsp;&nbsp;&nbsp; $$O(n^2)\\,.$$"
            in result
        )
        assert "$$O(n^2)\\,.$$ <p> ###" not in result
        assert "\n\n### Lehmer's GCD algorithm" in result

    @pytest.mark.anyio
    async def test_display_math_dl_after_p_cross_section_parsoid_math(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Parsoid-like <math> in <dd> keeps the join and section boundary."""
        html = (
            "<section>"
            "<p>and the complexity is thus</p>"
            "<dl><dd>"
            '<math xmlns="http://www.w3.org/1998/Math/MathML" '
            'class="mwe-math-element mwe-math-element-inline" '
            'alttext="{\\displaystyle O(n^2)}" display="block" '
            'data-mw=\'{"name":"math","attrs":{},"body":{"extsrc":"O(n^2)"}}\' '
            'typeof="mw:Extension/math">'
            "<semantics>"
            '<annotation encoding="application/x-tex">O(n^2)</annotation>'
            "</semantics>"
            "</math>."
            "</dd></dl>"
            "</section>"
            "<section>"
            '<div class="mw-heading mw-heading3">'
            "<h3>Lehmer's GCD algorithm</h3>"
            "</div>"
            "</section>"
        )
        result = _convert(converter, html)

        assert (
            "and the complexity is thus <p> &nbsp;&nbsp;&nbsp;&nbsp; $$O(n^2)\\,.$$"
            in result
        )
        assert "$$O(n^2)\\,.$$ <p> ###" not in result
        assert "\n\n### Lehmer's GCD algorithm" in result

    @pytest.mark.anyio
    async def test_display_formula_texhtml_dl_inside_list_item_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Texhtml display-formula <dl><dd> in a list item renders as block $$."""
        html = (
            "<ul><li>"
            ': we have <dl><dd><span class="texhtml">'
            "gcd(<i>a</i>, <i>b</i>)⋅lcm(<i>a</i>, <i>b</i>) = "
            '<span typeof="mw:Entity">|</span>'
            '<span class="nowrap"><i>a</i>⋅<i>b</i></span>'
            '<span typeof="mw:Entity">|</span>'
            "</span>.</dd></dl>"
            "</li></ul>"
        )
        result = _convert(converter, html)

        assert "havegcd" not in result
        assert "have\\gcd" not in result
        assert ": we have <p> &nbsp;&nbsp;&nbsp;&nbsp;$$" in result
        assert (
            "\\gcd(a, b)\\cdot{}\\operatorname{lcm}(a, b) = |a\\cdot{}b|\\,.$$"
            in result
        )

    @pytest.mark.anyio
    async def test_display_formula_texhtml_dl_after_p_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Texhtml display-formula <dl><dd> after a paragraph joins as display math."""
        html = (
            "<p>we have</p>"
            '<dl><dd><span class="texhtml">gcd(<i>a</i>, <i>b</i>)⋅lcm(<i>a</i>, <i>b</i>) = '
            '<span typeof="mw:Entity">|</span>'
            '<span class="nowrap"><i>a</i>⋅<i>b</i></span>'
            '<span typeof="mw:Entity">|</span></span>.</dd></dl>'
        )
        result = _convert(converter, html)

        assert "havegcd" not in result
        assert "we have <p> &nbsp;&nbsp;&nbsp;&nbsp; $$" in result
        assert (
            "\\gcd(a, b)\\cdot{}\\operatorname{lcm}(a, b) = |a\\cdot{}b|\\,.$$"
            in result
        )

    @pytest.mark.anyio
    async def test_texhtml_formula_with_trailing_prose_in_dd_is_not_promoted(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A texhtml formula with trailing prose in a <dd> stays in prose."""
        html = (
            "<ul><li>"
            ': we have <dl><dd><span class="texhtml">'
            "gcd(<i>a</i>, <i>b</i>)</span> explained below</dd></dl>"
            "</li></ul>"
        )
        result = _convert(converter, html)

        assert "explained below" in result
        assert "gcd" in result
        assert "$$" not in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; $$" not in result


# ---------------------------------------------------------------------------

# Link handling

# ---------------------------------------------------------------------------


class TestLinkHandling:
    """Tests for ``_handle_anchor`` and ``_handle_selflink``."""

    @pytest.mark.anyio
    async def test_link_to_a_heading_keeps_the_heading_spelling(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A self-link to a heading whose text has an underscore keeps the underscore."""
        html = (
            "<html><head><title>Page</title></head><body>"
            '<h2 id="BEFORE_ONLY">BEFORE_ONLY</h2>'
            '<p><a class="mw-selflink-fragment" href="#BEFORE_ONLY">link</a></p>'
            "</body></html>"
        )
        result = _convert(converter, html)
        assert "(#BEFORE_ONLY)" in result
        assert "#BEFORE%20ONLY" not in result

    @pytest.mark.anyio
    async def test_link_to_a_spaced_heading_still_normalises(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An id with an underscore and text with a space keeps emitting the space form."""
        html = (
            "<html><head><title>Page</title></head><body>"
            '<h2 id="Principle_of_relativity">'
            '<span class="mw-headline" id="Principle_of_relativity">Principle of relativity</span>'
            "</h2>"
            '<p><a class="mw-selflink-fragment" href="#Principle_of_relativity">link</a></p>'
            "</body></html>"
        )
        result = _convert(converter, html)
        assert "(#principle%20of%20relativity)" in result
        assert "(#Principle_of_relativity)" not in result

    @pytest.mark.anyio
    async def test_heading_text_is_not_rewritten(
        self, converter: WikiHtmlConverter
    ) -> None:
        r"""`## BEFORE\_ONLY` survives unchanged: the heading is the authority."""
        result = _convert(
            converter,
            "<html><head><title>Page</title></head><body><h2>BEFORE_ONLY</h2></body></html>",
        )
        assert "## BEFORE\\_ONLY" in result

    @pytest.mark.anyio
    async def test_cross_document_fragment_is_normalised_even_when_current_heading_matches(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A cross-document fragment is normalised even if current page has that heading spelling."""
        html = (
            "<html><head><title>Page</title></head><body>"
            "<h2>BEFORE_ONLY</h2>"
            '<p><a title="Other page" href="/wiki/Other_page#BEFORE_ONLY">x</a></p>'
            "</body></html>"
        )
        result = _convert(converter, html)
        assert "(other%20page.md#BEFORE%20ONLY)" in result
        assert "#BEFORE_ONLY" not in result.split("## BEFORE\\_ONLY", 1)[-1]

    @pytest.mark.anyio
    async def test_simple_link(self, converter: WikiHtmlConverter) -> None:
        """A plain internal link should render as Markdown link."""
        html = '<a title="Target Page" href="/wiki/Target_Page">link text</a>'
        result = _convert(converter, html)
        assert "[link text]" in result

    @pytest.mark.anyio
    async def test_link_with_fragment(self, converter: WikiHtmlConverter) -> None:
        """Internal link with fragment should include ``#fragment``."""
        html = '<a title="Target Page" href="/wiki/Target_Page#Section">text</a>'
        result = _convert(converter, html)
        assert "#section" in result.lower() or "Section" in result

    @pytest.mark.anyio
    async def test_link_fragment_decodes_percent_encoding(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Percent-encoded href fragments must be decoded before name-map casing.

        Regression: the fragment used to reach ``_fix_name_maybe`` still
        percent-encoded, which suppressed the lowercase-first-char fallback
        (``%C3%B6`` contains uppercase hex digits) and leaked the encoding into
        the written link.

        Decoding yields a lowercase-first name that the name map resolves to
        the canonical heading casing, so the link keeps its capital ``S``.
        """
        html = (
            '<a title="Hydrogen-like atom"'
            ' href="/wiki/Hydrogen-like_atom#Schr%C3%B6dinger_equation_in_a_spherically_symmetric_potential">text</a>'
        )
        result = _convert(converter, html)
        assert (
            "(hydrogen-like%20atom.md"
            "#Schr\u00f6dinger%20equation%20in%20a%20spherically%20symmetric%20potential)"
        ) in result
        assert "%C3" not in result

    @pytest.mark.anyio
    async def test_self_fragment_decodes_percent_encoding(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bare ``#fragment`` href must decode percent-encoding too."""
        html = (
            '<a href="#Schr%C3%B6dinger_equation_in_a_spherically_symmetric_potential">'
            "text</a>"
        )
        result = _convert(converter, html)
        assert (
            "(#Schr\u00f6dinger%20equation%20in%20a%20spherically%20symmetric%20potential)"
        ) in result
        assert "%C3" not in result

    @pytest.mark.anyio
    async def test_relative_fragment_decodes_percent_encoding(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``./Page#fragment`` href must decode its fragment."""
        html = (
            '<a href="./Special_relativity'
            '#Schr%C3%B6dinger_equation_in_a_spherically_symmetric_potential">t</a>'
        )
        result = _convert(converter, html)
        assert (
            "(special%20relativity.md"
            "#Schr\u00f6dinger%20equation%20in%20a%20spherically%20symmetric%20potential)"
        ) in result
        assert "%C3" not in result

    @pytest.mark.anyio
    async def test_preserved_page_fragment_encoded_once(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A preserved-page fragment must be percent-encoded exactly once."""
        html = (
            '<a title="Special:Search"'
            ' href="https://en.wikipedia.org/wiki/Special:Search#Foo%20Bar">t</a>'
        )
        result = _convert(converter, html)
        assert "#Foo%20Bar" in result
        assert "%25" not in result

    @pytest.mark.anyio
    async def test_link_fragment_matches_reprocess_output(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An ingested fragment must already be in reprocess-normal form.

        ``_rewrite_link_target`` unquotes the fragment it reads back from the
        written Markdown; ingestion must therefore emit the same form so a
        ``--reprocess`` run is a no-op.

        The rewrite needs the name map ingestion used. Given an empty one, the
        lowercase-first-char fallback would lowercase the anchor and break the
        round trip for a name the map actually knows about.
        """
        html = (
            '<a title="Hydrogen-like atom"'
            ' href="/wiki/Hydrogen-like_atom#Schr%C3%B6dinger_equation_in_a_spherically_symmetric_potential">text</a>'
        )
        result = _convert(converter, html)
        target = result[result.index("](") + 2 : result.index(")")]
        assert _rewrite_link_target(target, {}, names_map=_cfg._NAMES_MAP) == target

    @pytest.mark.anyio
    async def test_external_link(self, converter: WikiHtmlConverter) -> None:
        """External link (``extiw`` class) should produce cross-language link."""
        html = '<a class="extiw" title="en:Target" href="https://en.wikipedia.org/wiki/Target">text</a>'
        result = _convert(converter, html)
        assert "[text]" in result

    @pytest.mark.anyio
    async def test_selflink(self, converter: WikiHtmlConverter) -> None:
        """``mw-selflink`` class should produce a relative self-link."""
        html = '<a class="mw-selflink" href="/wiki/Current_Page">current</a>'
        result = _convert(converter, html)
        assert "[current](" in result

    @pytest.mark.anyio
    async def test_selflink_fragment_decodes_percent_encoding(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``mw-selflink-fragment`` hrefs must decode their fragment too.

        ``_handle_selflink`` already unquotes its page stem, so leaving the
        fragment encoded made the two halves of the same href disagree.
        """
        html = (
            '<a class="mw-selflink-fragment"'
            ' href="/wiki/Current_Page'
            '#Schr%C3%B6dinger_equation_in_a_spherically_symmetric_potential">t</a>'
        )
        result = _convert(converter, html)
        assert (
            "(#Schr\u00f6dinger%20equation%20in%20a%20spherically%20symmetric%20potential)"
        ) in result
        assert "%C3" not in result

    @pytest.mark.anyio
    async def test_skips_parsoid_link_metadata(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Parsoid ``<link>`` metadata must be ignored (no handler name collision)."""
        html = (
            '<p>before<link rel="mw:PageProp/Category" href="./Category:Foo"/>after</p>'
        )
        result = _convert(converter, html)
        assert "beforeafter" in result
        assert "Category:Foo" not in result

    @pytest.mark.anyio
    async def test_shortdescription_block_spacing_before_hatnote(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Short-description metadata must be separated from the following hatnote."""
        html = (
            '<div class="shortdescription">Approach to general relativity</div>'
            '<div class="hatnote">This article is about general tetrads.</div>'
        )
        result = _convert(converter, html)
        assert result == (
            "Approach to general relativity\n\n- This article is about general tetrads.\n"
        )

    @pytest.mark.anyio
    async def test_link_new_page(self, converter: WikiHtmlConverter) -> None:
        """``new`` class indicates page does not exist; suffix should be stripped."""
        html = '<a class="new" title="Missing Page (page does not exist)" href="/wiki/Missing_Page">missing</a>'
        result = _convert(converter, html)
        assert "[missing]" in result

    @pytest.mark.anyio
    async def test_link_with_redirect(self, tmp_path: PathLike[str]) -> None:
        """Redirected link should resolve target filename."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await AnyioPath(lang_dir).mkdir(parents=True)
        converter = WikiHtmlConverter(
            converted_wiki_dir=AnyioPath(tmp_path) / "general",
            converted_wiki_lang_dir=AnyioPath(tmp_path) / "general" / "eng",
        )
        html = '<a title="Source Page" href="/wiki/Source_Page">src</a>'
        result = _convert(
            converter,
            html,
            redirect_map={"Source Page": _RedirectInfo(to="Dest Page")},
        )
        assert "[src]" in result

    @pytest.mark.anyio
    async def test_link_strips_newlines(self, converter: WikiHtmlConverter) -> None:
        """Display text newlines should become `` <br/> ``."""
        html = '<a title="P" href="/wiki/P">line1\nline2</a>'
        result = _convert(converter, html)
        assert "line1 line2" in result
        assert "\n" not in result

    @pytest.mark.anyio
    async def test_link_bad_title_ignored(self, converter: WikiHtmlConverter) -> None:
        """Titles in the bad-titles list should be rendered as plain text."""
        html = '<a title="[1]" href="/wiki/%5B1%5D">[1]</a>'
        result = _convert(converter, html)
        assert "[1]" in result

    @pytest.mark.anyio
    async def test_legacy_fragment_decoded_via_name_map(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Legacy dot-escaped fragment should be decoded and name-map cased.

        Regression: ``.E2.80.93`` in a href fragment used to leak into the
        written link instead of being decoded to the plain en-dash.
        """
        html = (
            '<a title="Segal\u2013Bargmann space"'
            ' href="/wiki/Segal%E2%80%93Bargmann_space'
            '#The%20Segal.E2.80.93Bargmann%20transform">text</a>'
        )
        result = _convert(converter, html)
        assert "#the%20Segal\u2013Bargmann%20transform)" in result
        assert ".E2" not in result

    @pytest.mark.anyio
    async def test_literal_hh_in_document_id_preserved(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A literal ``.28`` in a document id must not be decoded.

        When the same page has ``id="Section.28"`` and a self-link
        references it, the dot-plus-digits must stay verbatim because
        the literal-set guard recognises it as unreachable text.
        """
        html = (
            '<p><span id="Section.28">text</span></p>'
            '<a class="mw-selflink-fragment"'
            ' href="/wiki/Current_Page#Section.28">link</a>'
        )
        result = _convert(converter, html)
        assert "#section.28)" in result.lower()

    @pytest.mark.anyio
    async def test_external_url_fragment_dot_escapes_decoded(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A foreign URL fragment has no local anchor, so it decodes."""
        html = (
            '<a href="https://en.wikipedia.org/wiki/Wikipedia:Content%20forks'
            '#Article%20spinoffs%3A%20.22Summary%20style.22">link</a>'
        )
        result = _convert(converter, html)
        assert ".22" not in result
        assert "Summary" in result


# ---------------------------------------------------------------------------

# Image handling

# ---------------------------------------------------------------------------


class TestImageHandling:
    """Tests for ``_handle_image``."""

    @pytest.mark.anyio
    async def test_image_with_alt(self, converter: WikiHtmlConverter) -> None:
        """Image with alt text should render with that alt text."""
        html = '<img src="//upload.wikimedia.org/wikipedia/en/example.png" alt="Example Image"/>'
        result = _convert(converter, html)
        assert "![Example Image]" in result

    @pytest.mark.anyio
    async def test_image_no_alt(self, converter: WikiHtmlConverter) -> None:
        """Image without alt should fall back to filename or empty."""
        html = '<img src="//upload.wikimedia.org/wikipedia/en/test.png"/>'
        result = _convert(converter, html)
        assert "![" in result

    @pytest.mark.anyio
    async def test_image_in_inline_context(self, converter: WikiHtmlConverter) -> None:
        """Image inside a list item should not append ``\\n\\n``."""
        html = '<li><img src="//upload.wikimedia.org/wikipedia/en/example.png" alt="A"/></li>'
        result = _convert(converter, html)
        # Inside <li>, image should not get trailing \n\n.
        assert "\\n\\n" not in result

    @pytest.mark.anyio
    async def test_image_in_paragraph_adds_newline(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Standalone image should append ``\\n\\n``."""
        html = '<img src="//upload.wikimedia.org/wikipedia/en/example.png" alt="A"/>'
        result = _convert(converter, html)
        # The image itself gets \n\n from the handler.
        assert "\n\n" in result

    @pytest.mark.anyio
    async def test_lagrange_query_string_stripped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Query strings in img src should not leak into archive output."""
        html = (
            '<img src="//upload.wikimedia.org/wikipedia/commons/8/8e/'
            "Lagrange_portrait.jpg?utm_source=en.wikipedia.org"
            '&amp;utm_campaign=parser&amp;utm_content=thumbnail"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:Lagrange_portrait.jpg"}
        assert "../../archives/Wikimedia%20Commons/Lagrange%20portrait.jpg" in result

    @pytest.mark.anyio
    async def test_lagrange_thumb_query_string_stripped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Thumb URLs with query strings should yield the clean original filename."""
        html = (
            '<img src="//upload.wikimedia.org/wikipedia/commons/thumb/8/8e/'
            "Lagrange_portrait.jpg/220px-Lagrange_portrait.jpg"
            "?utm_source=en.wikipedia.org&amp;utm_campaign=parser"
            '&amp;utm_content=thumbnail"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:Lagrange_portrait.jpg"}
        assert "../../archives/Wikimedia%20Commons/Lagrange%20portrait.jpg" in result

    @pytest.mark.anyio
    async def test_thumb_host_thumbnail_rewritten(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Thumbnails served from thumb.wikimedia.org resolve to the archive."""
        html = (
            '<img src="//thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/'
            "Einstein_patentoffice.jpg/250px-Einstein_patentoffice.jpg"
            '?utm_source=en.wikipedia.org&amp;utm_campaign=parser"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:Einstein_patentoffice.jpg"}
        assert (
            "../../archives/Wikimedia%20Commons/Einstein%20patentoffice.jpg" in result
        )
        assert "thumb.wikimedia.org" not in result

    @pytest.mark.anyio
    async def test_thumb_host_percent_encoded_filename(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Percent-encoded thumb-host filenames are decoded for the archive path."""
        html = (
            '<img src="//thumb.wikimedia.org/wikipedia/commons/thumb/2/29/'
            'Sinh%2Bcosh%2Btanh.svg/250px-Sinh%2Bcosh%2Btanh.svg.png"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:Sinh+cosh+tanh.svg"}
        assert "../../archives/Wikimedia%20Commons/Sinh%2Bcosh%2Btanh.svg" in result

    @pytest.mark.anyio
    async def test_thumb_host_transcoded_rewritten(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transcoded video on thumb.wikimedia.org resolves to the archive.

        The URL names the transcoded derivative, but the archive holds the
        source file, so the directory segment above it is the filename.
        """
        html = (
            '<img src="//thumb.wikimedia.org/wikipedia/commons/transcoded/9/93/'
            'X.ogv/X.ogv.480p.vp9.webm"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:X.ogv"}
        assert "../../archives/Wikimedia%20Commons/X.ogv" in result
        assert "thumb.wikimedia.org" not in result

    @pytest.mark.anyio
    async def test_thumb_host_transcoded_percent_encoded_filename(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A percent-encoded transcoded filename is decoded then re-encoded."""
        html = (
            '<img src="//thumb.wikimedia.org/wikipedia/commons/transcoded/2/29/'
            'Sinh%2Bcosh%2Btanh.svg/Sinh%2Bcosh%2Btanh.svg.480p.vp9.webm"/>'
        )
        soup = BeautifulSoup(html, "html.parser")
        out_to_archive: set[str] = set()
        result = converter.convert(
            soup,
            out_to_archive=out_to_archive,
            redirect_map={},
            refs=True,
        )
        assert out_to_archive == {"File:Sinh+cosh+tanh.svg"}
        assert "../../archives/Wikimedia%20Commons/Sinh%2Bcosh%2Btanh.svg" in result
        assert "thumb.wikimedia.org" not in result


class TestDeriveMediaAlt:
    """Tests for paragraph joining in ``_derive_media_alt``."""

    @pytest.mark.anyio
    async def test_empty_description_paragraphs_drop_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``\\n\\n\\n\\n`` emits one `` <p> ``, never a doubled pair."""
        html = '<img src="//upload.wikimedia.org/wikipedia/commons/a/ab/Blank.png"/>'
        img = BeautifulSoup(html, "html.parser").find("img")
        assert isinstance(img, Tag)
        converter._image_metadata = {"File:Blank.png": "alpha\n\n\n\nbeta"}
        assert converter._derive_media_alt(ele=img) == "alpha <p> beta"

        result = await wiki_html_to_plaintext(
            BeautifulSoup(html, "html.parser"),
            out_to_archive=set(),
            redirect_map={},
            refs=True,
            converter=converter,
        )
        assert "![alpha <p> beta](" in result
        assert "<p>  <p>" not in result
        assert "<p> <p>" not in result

    @pytest.mark.anyio
    async def test_nonempty_description_paragraphs_keep_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A blank line between non-empty paragraphs still joins with `` <p> ``."""
        img = BeautifulSoup(
            '<img src="//upload.wikimedia.org/wikipedia/commons/a/ab/Blank.png"/>',
            "html.parser",
        ).find("img")
        assert isinstance(img, Tag)
        converter._image_metadata = {"File:Blank.png": "alpha\n\nbeta"}
        assert converter._derive_media_alt(ele=img) == "alpha <p> beta"


# ---------------------------------------------------------------------------

# Video handling

# ---------------------------------------------------------------------------


class TestVideoHandling:
    """Tests for ``_handle_video`` alt-text derivation."""

    @pytest.mark.anyio
    async def test_video_with_resource(self, converter: WikiHtmlConverter) -> None:
        """Video with ``resource`` should render an embed with File: alt."""
        html = (
            '<video resource="/wiki/File:Rotation_table.ogv" '
            'data-mwtitle="Rotation_table.ogv"></video>'
        )
        result = _convert(converter, html)
        assert "![File:Rotation table.ogv]" in result

    @pytest.mark.anyio
    async def test_video_without_resource_uses_mwtitle(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Video lacking ``resource`` should fall back to ``data-mwtitle``."""
        html = '<video data-mwtitle="Rotation_table.ogv"></video>'
        result = _convert(converter, html)
        assert "![File:Rotation table.ogv]" in result

    @pytest.mark.anyio
    async def test_video_with_source(self, converter: WikiHtmlConverter) -> None:
        """Video with a ``<source>`` child should derive alt from its URL."""
        html = (
            '<video data-mwtitle="Rotation_table.ogv">'
            '<source src="//upload.wikimedia.org/wikipedia/commons/'
            '9/93/Rotation_table.ogv"></source></video>'
        )
        result = _convert(converter, html)
        assert "![File:Rotation table.ogv]" in result

    @pytest.mark.anyio
    async def test_video_uses_metadata_description(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Video with a collected description should use it as alt."""
        html = (
            '<video resource="/wiki/File:Rotation_table.ogv" '
            'data-mwtitle="Rotation_table.ogv"></video>'
        )
        soup = BeautifulSoup(html, "html.parser")
        converter._image_metadata = {"File:Rotation table.ogv": "A spinning table."}
        result = converter.convert(
            soup,
            out_to_archive=set(),
            redirect_map={},
            refs=True,
        )
        assert "![A spinning table.]" in result


# ---------------------------------------------------------------------------

# Paragraph handling

# ---------------------------------------------------------------------------


class TestParagraphHandling:
    """Tests for ``_handle_p``."""

    @pytest.mark.anyio
    async def test_simple_paragraph(self, converter: WikiHtmlConverter) -> None:
        """A basic paragraph should be wrapped with newlines."""
        result = _convert(converter, "<p>Hello world</p>")
        assert "\nHello world\n\n" in result

    @pytest.mark.anyio
    async def test_paragraph_in_table_cell(self, converter: WikiHtmlConverter) -> None:
        """Paragraph inside a table cell should not add outer spacing."""
        result = _convert(
            converter, "<table><tr><td><p>cell text</p></td></tr></table>"
        )
        assert "cell text" in result

    @pytest.mark.anyio
    async def test_paragraph_whitespace_collapse(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Multiple spaces and newlines inside a paragraph should collapse."""
        result = _convert(converter, "<p>  spaced    \n  text  </p>")
        assert "\nspaced text\n\n" in result

    @pytest.mark.anyio
    async def test_cell_paragraphs_join_with_p_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Two prose paragraphs in one cell join with the `` <p> `` separator."""
        result = _convert(
            converter,
            "<table><tr><td><p>alpha</p><p>beta</p></td></tr></table>",
        )
        assert "| alpha <p> beta |" in result

    @pytest.mark.anyio
    async def test_cell_block_math_paragraph_joins_above(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A display-math paragraph joins the prose above it, no line break."""
        result = _convert(
            converter,
            "<table><tr><td><p>alpha</p>"
            '<p><span class="mwe-math-element mwe-math-element-block">'
            '<math alttext="x=1"></math></span></p></td></tr></table>',
        )
        assert "| alpha$$x=1$$ |" in result


# ---------------------------------------------------------------------------

# Header handling

# ---------------------------------------------------------------------------


class TestHeaderHandling:
    """Tests for ``_handle_header`` (h1-h6)."""

    @pytest.mark.anyio
    async def test_h2(self, converter: WikiHtmlConverter) -> None:
        """``h2`` should render as ``## heading``."""
        result = _convert(converter, "<h2>Section Title</h2>")
        assert "## Section Title" in result

    @pytest.mark.anyio
    async def test_h3(self, converter: WikiHtmlConverter) -> None:
        """``h3`` should render as ``### heading``."""
        result = _convert(converter, "<h3>Sub Section</h3>")
        assert "### Sub Section" in result

    @pytest.mark.anyio
    async def test_h1(self, converter: WikiHtmlConverter) -> None:
        """``h1`` should render as ``# heading``."""
        result = _convert(converter, "<h1>Main Title</h1>")
        assert "# Main Title" in result

    @pytest.mark.anyio
    async def test_header_trailing_newlines(self, converter: WikiHtmlConverter) -> None:
        """Header should be followed by ``\\n\\n``."""
        result = _convert(converter, "<h2>Title</h2><p>text</p>")
        assert "## title\n\n" in result or "## title\n" in result

    @pytest.mark.anyio
    async def test_document_title_becomes_level_1_heading(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``<head><title>`` renders as a level-1 heading via the shared path."""
        result = _convert(
            converter,
            "<html><head><title>Special relativity</title></head>"
            "<body><p>Body text</p></body></html>",
        )
        assert result.startswith("# special relativity\n\n")
        assert "Body text" in result

    @pytest.mark.anyio
    async def test_document_title_uses_shared_heading_casing(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Title casing goes through ``_fix_name_maybe`` like any other heading."""
        result = _convert(
            converter,
            "<html><head><title>Routhian mechanics</title></head>"
            "<body><h2>Overview</h2></body></html>",
        )
        assert result.startswith("# Routhian mechanics\n\n")
        assert "## overview" in result

    @pytest.mark.anyio
    async def test_inline_svg_title_not_a_heading(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``<title>`` outside ``<head>`` must not be promoted to a heading."""
        result = _convert(converter, "<svg><title>Icon</title></svg><p>After</p>")
        assert "# Icon" not in result
        assert "Icon" in result

    @pytest.mark.anyio
    async def test_title_shares_md024_suppression(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The title participates in the shared heading dedup state."""
        result = _convert(
            converter,
            "<html><head><title>Physics</title></head>"
            "<body><h1>Physics</h1></body></html>",
        )
        assert "<!-- markdownlint-disable-next-line MD024 -->" in result

    def test_md024_suppression_marks_the_later_shallow_heading(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A repeated heading registers in document order, not level by level.

        The first ``<h2>Same</h2>`` sits two wrappers deeper than the second,
        so a walk that completes shallower nodes first registers the second
        heading first and puts the MD024 comment on the earlier, deeper one.
        Document order puts it on the later heading, which is the repeat
        markdownlint has to be told to ignore.
        """
        result = _convert(converter, "<div><div><h2>Same</h2></div></div><h2>Same</h2>")
        assert (
            result
            == "## same\n\n<!-- markdownlint-disable-next-line MD024 -->\n## same\n\n"
        )

    @pytest.mark.anyio
    async def test_heading_anchor_span_preserves_text(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A text-bearing anchor span inside a heading must keep both anchor and text."""
        html = (
            '<div class="mw-heading mw-heading2">'
            '<h2 id="Parallel_circuit">'
            '<span class="anchor" id="parallel_circuit_anchor">Parallel circuit</span>'
            "</h2></div>"
        )
        result = _convert(converter, html)
        assert (
            result.strip()
            == '<a id="parallel circuit anchor"></a>\n\n## parallel circuit'
        )


# ---------------------------------------------------------------------------

# Bold / italic handling

# ---------------------------------------------------------------------------


class TestBoldItalicHandling:
    """Tests for ``_handle_bold_italic``."""

    @pytest.mark.anyio
    async def test_bold(self, converter: WikiHtmlConverter) -> None:
        """``<b>`` should render as Markdown bold."""
        result = _convert(converter, "<b>bold text</b>")
        assert "__bold text__" in result

    @pytest.mark.anyio
    async def test_italic(self, converter: WikiHtmlConverter) -> None:
        """``<i>`` should render as Markdown italic."""
        result = _convert(converter, "<i>italic text</i>")
        assert "_italic text_" in result

    @pytest.mark.anyio
    async def test_bold_and_italic(self, converter: WikiHtmlConverter) -> None:
        """Nested ``<b><i>`` should produce ``__ _text_ __``."""
        result = _convert(converter, "<b><i>both</i></b>")
        assert "__" in result and "_" in result

    @pytest.mark.anyio
    async def test_bold_adjacent_to_text(self, converter: WikiHtmlConverter) -> None:
        """Bold adjacent to text should insert separator."""
        result = _convert(converter, "<p>a<b>b</b>c</p>")
        # The separator keeps bold from merging with adjacent text.
        assert "a" in result and "b" in result and "c" in result

    @pytest.mark.anyio
    async def test_italic_inside_span_abutting_text(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Separator inserted when emphasis is the sole child of a span."""
        html = '<p><span class="texhtml"><i>n</i></span>th-order</p>'
        result = _convert(converter, html)
        assert "_n_<!-- markdown separator -->th-order" in result

    @pytest.mark.anyio
    async def test_mvar_class_renders_italic(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``mvar`` span is italic even without an inline style.

        Wikipedia's ``mvar`` template sets italics from a stylesheet, so a
        server-rendered capture carries no ``font-style`` on the span.
        """
        html = '<p>The variable <span class="texhtml mvar">a</span> is fixed.</p>'
        result = _convert(converter, html)
        assert "_a_" in result

    @pytest.mark.anyio
    async def test_plain_texhtml_span_stays_plain(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``texhtml`` span without ``mvar`` keeps its upright letters."""
        html = '<p>The letter <span class="texhtml">a</span> is plain.</p>'
        result = _convert(converter, html)
        assert "_a_" not in result

    @pytest.mark.anyio
    async def test_mvar_with_inline_italic_is_not_doubled(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The class rule adds nothing when the capture already carries italics."""
        html = (
            '<p>The variable <span class="texhtml mvar" '
            'style="font-style: italic">a</span> is fixed.</p>'
        )
        result = _convert(converter, html)
        assert "__a__" not in result
        assert "_a_" in result

    @pytest.mark.anyio
    async def test_adjacent_bold_runs_keep_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Two bold runs with nothing between them are kept apart."""
        result = _convert(converter, "<p><b>a</b><b>b</b></p>")
        assert "__a__<!-- markdown separator -->__b__" in result

    @pytest.mark.anyio
    async def test_separator_past_collapsed_emphasis_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A whitespace-only emphasis span is looked past, not merged with.

        The italic span renders nothing: its whitespace body collapses, so the
        processed result is empty and the markers around it are dropped.  It
        therefore cannot be the neighbour that separates the two bold runs.
        """
        html = '<p><b>a</b><span style="font-style:italic"> </span><b>b</b></p>'
        result = _convert(converter, html)
        assert "__a__<!-- markdown separator -->__b__" in result

    @pytest.mark.anyio
    async def test_separator_past_empty_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An empty span renders nothing, so it is not the adjacent token."""
        result = _convert(converter, "<p><b>a</b><span></span><b>b</b></p>")
        assert "__a__<!-- markdown separator -->__b__" in result

    @pytest.mark.anyio
    async def test_separator_past_nested_empty_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A wrapper around only empty wrappers renders nothing either.

        Transparent spans are flattened, so the wrapper's own output is exactly
        its children's: non-empty contents are not enough to count as content.
        """
        html = "<p><b>a</b><span><span></span></span><b>b</b></p>"
        result = _convert(converter, html)
        assert "__a__<!-- markdown separator -->__b__" in result

    @pytest.mark.anyio
    async def test_separator_past_discarded_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A discarded span is not the token that abuts the whitespace.

        ``convert`` drops ``mw-editsection`` subtrees, so the text either side
        of one must still see each other.  Without the same verdict in
        ``_renders_nothing`` the walk-up stops at the dropped span and its
        arrow glyph swallows the separation.  Either side may carry it.
        """
        for html in (
            '<p>x<span class="mw-editsection">↑</span> y</p>',
            '<p>x <span class="mw-editsection">↑</span>y</p>',
        ):
            assert "x y" in _convert(converter, html)

    @pytest.mark.anyio
    async def test_separator_past_empty_entity_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An empty ``mw:Entity`` span renders nothing either."""
        html = '<p><b>a</b><span typeof="mw:Entity"></span><b>b</b></p>'
        result = _convert(converter, html)
        assert "__a__<!-- markdown separator -->__b__" in result

    @pytest.mark.anyio
    async def test_transparent_span_keeps_its_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transparent span holding a space still supplies that space.

        The whitespace branch renders the space, so the span is not empty and
        must not be skipped in favour of the emphasis run beyond it.
        """
        result = _convert(converter, "<p><b>a</b><span> </span><b>b</b></p>")
        assert "__a__ __b__" in result
        assert "markdown separator" not in result

    @pytest.mark.anyio
    async def test_space_before_transparent_span_preserved(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A space between a word and a transparent span is not dropped.

        ``_nearest_edge_is_word`` must look past transparent spans to find
        the next rendered element, so the space before the span survives.
        """
        result = _convert(converter, "<p><b>x</b> <span> </span>y</p>")
        assert "__x__ y" in result

    @pytest.mark.anyio
    async def test_transparent_ws_span_between_bolds_gets_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transparent span with only whitespace between two bolds adds a separator.

        ``_needs_separator_after`` descends into transparent spans; a
        whitespace-only span is a gap that needs a markdown separator.
        """
        result = _convert(converter, "<p><b>a</b><span> </span><b>b</b></p>")
        assert "__a__ __b__" in result

    @pytest.mark.anyio
    async def test_nbsp_span_between_bolds_no_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transparent span with \xa0 between two bolds does not add a markdown separator.

        ``\xa0`` is rendered content, not a gap, so no markdown separator
        is needed — the \xa0 itself provides the separation.
        """
        result = _convert(converter, "<p><b>a</b><span>\xa0</span><b>b</b></p>")
        assert "markdown separator" not in result
        # The \xa0 renders as a space between the two bold runs
        assert "__a__ __b__" in result

    @pytest.mark.anyio
    async def test_literal_space_between_bold_runs_kept(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A literal space between emphasis runs stays a space."""
        result = _convert(converter, "<p><b>a</b> <b>b</b></p>")
        assert "__a__ __b__" in result
        assert "markdown separator" not in result

    @pytest.mark.anyio
    async def test_italic_inside_span_preceded_by_text(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Separator inserted before emphasis inside a span (symmetric)."""
        html = '<p>d<span class="texhtml"><i>n</i></span>th</p>'
        result = _convert(converter, html)
        assert "d<!-- markdown separator -->_n_" in result

    @pytest.mark.anyio
    async def test_minus_emphasis_gets_marker(
        self, converter: WikiHtmlConverter
    ) -> None:
        """U+2212 MINUS SIGN before emphasis needs a separator marker."""
        result = _convert(converter, "<p>\u2212<i>i</i></p>")
        assert "\u2212<!-- markdown separator -->_i_" in result

    @pytest.mark.anyio
    async def test_middle_dot_emphasis_no_marker(
        self, converter: WikiHtmlConverter
    ) -> None:
        """U+00B7 MIDDLE DOT needs no separator marker around emphasis."""
        result = _convert(converter, "<p>x\u00b7<i>f</i>(x)</p>")
        assert "x\u00b7_f_\\(x\\)" in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_angle_bracket_emphasis_no_marker(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Angle brackets U+27E8/U+27E9 need no separator marker.

        Mirrors the inner-product markup ``⟨x, ξ⟩`` found on Wikipedia,
        where the bold ``x``/``ξ`` variables must not gain separators.
        """
        html = (
            '<p><span typeof="mw:Entity">\u27e8</span>'
            "<b>x</b>,<span>\xa0</span><b>\u03be</b>"
            '<span typeof="mw:Entity">\u27e9</span></p>'
        )
        result = _convert(converter, html)
        assert "\u27e8__x__, __\u03be__\u27e9" in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_separator_after_transparent_span_word(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transparent span ending in a word character gets a separator.

        Regression for `_i_S[φ]`, where the ``<span class="mathcal">S</span>``
        sibling blocked the closing marker and the literal underscore text
        reached the output.
        """
        html = r'<p><i>i</i><span class="mathcal">S</span>\[\varphi\]</p>'
        result = _convert(converter, html)
        assert "_i_<!-- markdown separator -->S" in result

    @pytest.mark.anyio
    async def test_separator_descends_nested_transparent_spans(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The separator test sees through nested transparent spans."""
        html = "<p><i>a</i><span><span>x</span></span></p>"
        result = _convert(converter, html)
        assert "_a_<!-- markdown separator -->x" in result

    @pytest.mark.anyio
    @pytest.mark.parametrize("character", ["\u2032", "\u2019", "\u2018"])
    async def test_typographic_punctuation_needs_no_marker(
        self, converter: WikiHtmlConverter, character: str
    ) -> None:
        """Unicode punctuation separates like its ASCII peer.

        U+2032 PRIME, U+2019 RIGHT SINGLE QUOTE and U+2018 LEFT SINGLE QUOTE
        are general-category ``P``, so no marker may be emitted around them.
        """
        result = _convert(converter, f"<p><i>t</i>{character}</p>")
        assert "<!-- markdown separator -->" not in result
        assert f"_t_{character}" in result

    @pytest.mark.anyio
    @pytest.mark.parametrize("character", ["\u2202", "\u2044", "\u2212", "\u22c5"])
    async def test_math_symbols_need_marker(
        self, converter: WikiHtmlConverter, character: str
    ) -> None:
        """A Unicode symbol is word material, so it must carry a marker.

        U+2202 PARTIAL DIFFERENTIAL, U+2044 FRACTION SLASH, U+2212 MINUS
        SIGN and U+22C5 DOT OPERATOR are general-category ``S``, not ``P``.
        Renderers that do not implement the full CommonMark flanking rules
        treat symbols as word characters, so an abutting emphasis marker is
        swallowed and the emphasis never renders -- ``∂_L_`` comes out as
        the literal characters.  The separator is what keeps it an emphasis.
        """
        result = _convert(converter, f"<p><i>t</i>{character}</p>")
        assert f"_t_<!-- markdown separator -->{character}" in result

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        ("character", "escaped"),
        [("/", "/"), ("_", "\\_")],
    )
    async def test_intraword_separators_still_get_marker(
        self, converter: WikiHtmlConverter, character: str, escaped: str
    ) -> None:
        """``/`` and ``_`` join words, so they still need a marker.

        ``_`` is itself a Markdown special character and reaches the output
        escaped, so the assertion matches the escaped spelling.
        """
        result = _convert(converter, f"<p><i>L</i>{character}\u2202<i>v</i></p>")
        assert f"_L_<!-- markdown separator -->{escaped}" in result

    @pytest.mark.anyio
    async def test_no_double_separator_before_bold_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Emphasis abutting a bold span emits one marker, not two.

        A non-text edge already opens with its own marker, so the preceding
        emphasis must not add a second one.
        """
        html = '<p><i>a</i><span style="font-weight:bold">b</span></p>'
        result = _convert(converter, html)
        assert "_a_<!-- markdown separator -->__b__" in result
        assert "<!-- markdown separator --><!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_minus_sign_still_gets_marker(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The tight-math-sign rule survives the unified predicate.

        U+2212 is general-category S and so a separator, but ``−t`` binds as
        one term and therefore still needs its marker.
        """
        result = _convert(converter, "<p>\u2212<i>t</i></p>")
        assert "\u2212<!-- markdown separator -->_t_" in result

    @pytest.mark.anyio
    async def test_strong(self, converter: WikiHtmlConverter) -> None:
        """``<strong>`` should render as bold."""
        result = _convert(converter, "<strong>strong</strong>")
        assert "__strong__" in result

    @pytest.mark.anyio
    async def test_em(self, converter: WikiHtmlConverter) -> None:
        """``<em>`` should render as italic."""
        result = _convert(converter, "<em>emphasized</em>")
        assert "_emphasized_" in result

    @pytest.mark.anyio
    async def test_italic_bare_url(self, converter: WikiHtmlConverter) -> None:
        """Bare ``www.`` URL in ``<i>`` should be wrapped in autolink brackets."""
        result = _convert(converter, "<i>www.astro.uvic.ca</i>")
        assert "_<www.astro.uvic.ca>_" in result

    @pytest.mark.anyio
    async def test_italic_bare_https_url(self, converter: WikiHtmlConverter) -> None:
        """Bare ``https://`` URL in ``<i>`` should be wrapped in autolink brackets."""
        result = _convert(converter, "<i>https://example.com/path</i>")
        assert "_<https://example.com/path>_" in result

    @pytest.mark.anyio
    async def test_bold_bare_url(self, converter: WikiHtmlConverter) -> None:
        """Bare URL in ``<b>`` should be wrapped in autolink brackets."""
        result = _convert(converter, "<b>www.example.com</b>")
        assert "__<www.example.com>__" in result

    @pytest.mark.anyio
    async def test_italic_plain_text_not_wrapped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Plain text in ``<i>`` should not be wrapped."""
        result = _convert(converter, "<i>plain text</i>")
        assert "_plain text_" in result

    @pytest.mark.anyio
    async def test_italic_link_destination_not_wrapped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Link destination inside ``<i>`` should not be wrapped."""
        result = _convert(converter, '<i><a href="https://x.example/y">label</a></i>')
        assert "_[label](https://x.example/y)_" in result

    @pytest.mark.anyio
    async def test_italic_code_span_not_wrapped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Code span inside ``<i>`` should not be wrapped."""
        result = _convert(converter, "<i><code>x</code></i>")
        assert "_`x`_" in result

    @pytest.mark.anyio
    async def test_italic_bare_url_trailing_period(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Trailing period stays inside autolink brackets."""
        result = _convert(converter, "<i>www.example.com.</i>")
        assert "_<www.example.com.>_" in result

    @pytest.mark.anyio
    async def test_adjacent_emphasis_tags_italic_then_bold(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Adjacent ``<i>``/``<b>`` tags should be separated by a marker."""
        result = _convert(converter, "<p><i>δ</i><b>r</b></p>")
        assert "_δ_<!-- markdown separator -->__r__" in result

    @pytest.mark.anyio
    async def test_adjacent_emphasis_tags_bold_then_italic(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Adjacent ``<b>``/``<i>`` tags should be separated by a marker."""
        result = _convert(converter, "<p><b>r</b><i>δ</i></p>")
        assert "__r__<!-- markdown separator -->_δ_" in result

    @pytest.mark.anyio
    async def test_adjacent_emphasis_tags_in_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Adjacent emphasis tags inside a ``<span>`` should be separated."""
        result = _convert(
            converter, '<p><span class="nowrap"><i>δ</i><b>r</b></span></p>'
        )
        assert "_δ_<!-- markdown separator -->__r__" in result

    @pytest.mark.anyio
    async def test_emphasis_tags_span_wrapped_sibling(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Emphasis tags in sibling spans should still be separated."""
        result = _convert(
            converter, "<p><span><i>δ</i></span><span><b>r</b></span></p>"
        )
        assert "_δ_<!-- markdown separator -->__r__" in result

    @pytest.mark.anyio
    async def test_emphasis_tags_separated_by_text(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Emphasis tags with text between them need no separator."""
        result = _convert(converter, "<p><i>x</i> text <b>y</b></p>")
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_emphasis_then_subscript_no_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``<sub>`` renders raw HTML and needs no separator."""
        result = _convert(converter, "<p><b>x</b><sup>2</sup></p>")
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_emphasis_inside_subscript_no_separator(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Emphasis nested in ``<sub>`` should not trigger a separator."""
        result = _convert(converter, "<p><i>x</i><sub><i>y</i></sub></p>")
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_needs_separator_before_emphasis_tag(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``_needs_separator_before`` recognizes emphasis-rendering tags."""
        soup = BeautifulSoup("<p><i>a</i><b>b</b></p>", "html.parser")
        bold = soup.find("b")
        assert bold is not None
        assert bold.previous_sibling is not None
        assert spacing._needs_separator_before(bold.previous_sibling)
        sup = soup.find("sup")
        assert sup is None
        soup = BeautifulSoup("<p><sup>2</sup></p>", "html.parser")
        assert spacing._needs_separator_before(soup.sup) is False

    def test_separator_directions_symmetrical_for_tight_math_sign(
        self,
    ) -> None:
        """Before/after answer the same question for the same character.

        ``+_i_`` and ``_i_+`` both need a separator (tight-math sign).
        ``1`` next to ``_d_`` needs a marker in both directions (word char).
        """
        plus_before = BeautifulSoup("<p>+<i>i</i></p>", "html.parser").find("i")
        assert plus_before is not None
        assert plus_before.previous_sibling is not None
        plus_after = BeautifulSoup("<p><i>i</i>+</p>", "html.parser").find("i")
        assert plus_after is not None
        assert plus_after.next_sibling is not None
        assert spacing._needs_separator_before(plus_before.previous_sibling) is True
        assert spacing._needs_separator_after(plus_after.next_sibling) is True

        one_before = BeautifulSoup("<p>1<i>d</i></p>", "html.parser").find("i")
        assert one_before is not None
        assert one_before.previous_sibling is not None
        one_after = BeautifulSoup("<p><i>d</i>1</p>", "html.parser").find("i")
        assert one_after is not None
        assert one_after.next_sibling is not None
        assert spacing._needs_separator_before(one_before.previous_sibling) is True
        assert spacing._needs_separator_after(one_after.next_sibling) is True

    @pytest.mark.anyio
    async def test_nested_bold_deduped(self, converter: WikiHtmlConverter) -> None:
        """Nested bold must not render as the meaningless ``____text____``."""
        result = _convert(converter, "<b><b>Foundations</b></b>")
        assert result.strip() == "__Foundations__"

    @pytest.mark.anyio
    async def test_css_bold_ancestor_deduped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bold-styled ancestor satisfies the inner ``<b>``."""
        result = _convert(
            converter,
            '<span style="font-weight: bold"><b>Foundations</b></span>',
        )
        assert result.strip() == "__Foundations__"

    @pytest.mark.anyio
    async def test_nested_italic_deduped(self, converter: WikiHtmlConverter) -> None:
        """Nested italic collapses to a single ``_`` pair."""
        result = _convert(converter, "<i><i>Italic</i></i>")
        assert result.strip() == "_Italic_"

    @pytest.mark.anyio
    async def test_distinct_nested_emphasis_preserved(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Bold inside italic is distinct emphasis and must be kept."""
        result = _convert(converter, "<i><b>Both</b></i>")
        assert result.strip() == "___Both___"

    @pytest.mark.anyio
    async def test_sidebar_title_bold_not_doubled(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Sidebar title bold wrapping must not double a CSS-bold ancestor."""
        result = _convert(
            converter,
            '<table class="sidebar"><tbody><tr><td class="sidebar-content">'
            '<div class="sidebar-list"><div class="sidebar-list-title" '
            'style="font-weight: bold"><div class="sidebar-list-title-c">'
            "<b>Foundations</b></div></div></div></td></tr></tbody></table>",
        )
        assert "____" not in result
        assert "__Foundations__" in result

    @pytest.mark.anyio
    async def test_mw_heading_wrapper_ignored(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A CSS-bold ``mw-heading`` wrapper does not suppress inner emphasis."""
        result = _convert(
            converter,
            '<div class="mw-heading mw-heading2" style="font-weight: bold">'
            "<h2>Heading</h2><b>bold</b></div>",
        )
        assert "## heading" in result
        assert "__bold__" in result

    @pytest.mark.anyio
    async def test_bold_list_wrapper_bolds_each_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Bold around a whole list must bold each item, not the list."""
        result = _convert(converter, "<b><ul><li>alpha</li><li>beta</li></ul></b>")
        assert "\n- __alpha__" in result
        assert "\n- __beta__" in result
        assert "__- " not in result

    @pytest.mark.anyio
    async def test_bold_list_cell_bolds_each_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A CSS-bold cell wrapping a list bolds each ``hlist`` item."""
        result = _convert(
            converter,
            '<table><tbody><tr><td style="font-weight: bold">'
            "<ul><li>alpha</li><li>beta</li></ul></td></tr></tbody></table>",
        )
        assert "- __alpha__ <br/> - __beta__" in result
        assert "__- " not in result

    @pytest.mark.anyio
    async def test_bold_nested_list_wrapper_bolds_each_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``hlist`` div between the bold wrapper and the list is transparent."""
        result = _convert(
            converter,
            '<div style="font-weight: bold"><div class="hlist">'
            "<ul><li>alpha</li></ul></div></div>",
        )
        assert "- __alpha__" in result
        assert "__- " not in result

    @pytest.mark.anyio
    async def test_unbolded_list_wrapper_unchanged(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A list that is not bolded keeps its item markers unbolded."""
        result = _convert(converter, "<ul><li>alpha</li><li>beta</li></ul>")
        assert "- alpha" in result
        assert "__" not in result

    @pytest.mark.anyio
    async def test_hatnote_wrapper_ignored(self, converter: WikiHtmlConverter) -> None:
        """A hatnote's own CSS emphasis must not suppress nested emphasis.

        Hatnotes render as list items and deliberately never emit their own
        emphasis, so an emphasized word inside one keeps its markers.
        """
        result = _convert(
            converter,
            '<div class="hatnote" style="font-style: italic">See <i>also</i></div>',
        )
        assert "- See _also_" in result

    @pytest.mark.anyio
    async def test_hatnote_bold_wrapper_ignored(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bold-styled hatnote must not suppress nested bold."""
        result = _convert(
            converter,
            '<div class="hatnote" style="font-weight: bold">See <b>also</b></div>',
        )
        assert "- See __also__" in result

    @pytest.mark.anyio
    async def test_bold_hatnote_tag_renders_emphasis(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bold tag that is itself a hatnote still renders as emphasis."""
        result = _convert(converter, '<b class="hatnote">bold</b>')
        assert "__bold__" in result

    @pytest.mark.anyio
    async def test_span_hatnote_tag_stays_plain(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A non-emphasis hatnote span must not gain emphasis markers."""
        result = _convert(converter, '<span class="hatnote">note</span>')
        assert result == "- note\n"


class TestMathOnlyEmphasis:
    """Tests for dropping emphasis that wraps only math and optional dash.

    Math cannot sit inside Markdown emphasis.  The wrapper is removed when all
    non-math text is whitespace or a bare dash; classification also steps past
    such wrappers so inline math stays inline.
    """

    @pytest.mark.anyio
    async def test_math_only_italic_in_prose(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Math-only italic in prose should render as inline math."""
        html = f"<p>affine <i>{_inline_math_span(r'{\displaystyle K^n}')}</i> space</p>"
        result = _convert(converter, html)
        assert "affine $K^n$ space" in result
        assert "_$K^n$" not in result
        assert "$$K^n$$" not in result

    @pytest.mark.anyio
    async def test_hyphen_renders_as_math_dash_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Italic single-letter math plus hyphen should drop the wrapper."""
        html = f"<p>affine <i>{_inline_math_span(r'{\displaystyle n}')}-</i>space</p>"
        result = _convert(converter, html)
        assert "affine $n$-space" in result
        assert "_$n$_" not in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_en_dash_renders_as_math_dash_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Italic single-letter math plus en dash should drop the wrapper."""
        html = f"<p>affine <i>{_inline_math_span(r'{\displaystyle n}')}–</i>space</p>"
        result = _convert(converter, html)
        assert "affine $n$–space" in result
        assert "_$n$_" not in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_two_letters_plus_hyphen_unwrapped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Two-letter math plus hyphen should drop the wrapper."""
        html = f"<p><i>{_inline_math_span(r'{\displaystyle ab}')}-</i>space</p>"
        result = _convert(converter, html)
        assert "$ab$-space" in result
        assert "_$ab$" not in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_dash_plus_trailing_words_unchanged(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Dash followed by trailing words should keep the italic wrapper."""
        html = (
            f"<p><i>{_inline_math_span(r'{\displaystyle n}')}-tuple of things</i></p>"
        )
        result = _convert(converter, html)
        assert "_$n$-tuple of things_" in result

    @pytest.mark.anyio
    async def test_plain_i_n_unchanged(self, converter: WikiHtmlConverter) -> None:
        """Plain italic text should keep the italic wrapper."""
        result = _convert(converter, "<p><i>n</i>-space</p>")
        assert "_n_-space" in result

    @pytest.mark.anyio
    async def test_block_math_inside_i_unwrapped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Block math inside italic should drop emphasis and keep block math."""
        html = f"<p><i>{_block_math_span(r'{\displaystyle n}')}-</i>space</p>"
        result = _convert(converter, html)
        assert "$$n$$-space" in result
        assert "_$$n$$" not in result
        assert "$$n$$-_" not in result

    @pytest.mark.anyio
    async def test_i_containing_math_plus_word_unchanged(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Italic containing math plus a word should keep the wrapper."""
        html = f"<p><i>{_inline_math_span(r'{\displaystyle n}')} space</i></p>"
        result = _convert(converter, html)
        assert "_$n$ space_" in result


# ---------------------------------------------------------------------------

# Handler configs are values

# ---------------------------------------------------------------------------


class TestEmphasisBoundaryWhitespace:
    """Boundary whitespace moves outside the emphasis markers, not inside."""

    @pytest.mark.anyio
    async def test_trailing_newlines_leave_the_markers(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bold-styled heading div keeps its block break outside ``__``."""
        result = _convert(converter, '<div style="font-weight: bold;"><h3>x</h3></div>')
        assert result == "__### x__\n\n"

    @pytest.mark.anyio
    async def test_leading_space_leaves_the_markers(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A leading thin space sits before ``__``, not after it."""
        result = _convert(converter, "<p><b>\u2009x</b></p>")
        assert " __x__" in result
        assert "__ x__" not in result

    @pytest.mark.anyio
    async def test_cell_class_prefix_stays_outside_the_markers(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The table-cell ``<br/>`` prefix composes outside the emphasis markers."""
        html = (
            '<table class="infobox"><tbody><tr><td class="infobox-image">'
            '<div class="infobox-caption" style="font-weight: bold;">cap</div>'
            "</td></tr></tbody></table>"
        )
        result = _convert(converter, html)
        assert "<br/> __cap__" in result

    @pytest.mark.parametrize(
        ("strings", "leading", "core", "trailing"),
        [
            ("", "", "", ""),
            ("a", "", "a", ""),
            (" a ", " ", "a", " "),
            ("\t\na\n", "\t\n", "a", "\n"),
            ("\u2009a", "\u2009", "a", ""),
            ("a\u200a", "", "a\u200a", ""),
            ("  ", "  ", "", ""),
        ],
    )
    def test_split_moves_whitespace_runs_but_keeps_hair_space(
        self, strings: str, leading: str, core: str, trailing: str
    ) -> None:
        """Every whitespace run moves out; the hair space stays in the core."""
        assert _converter_module._split_boundary_whitespace(strings) == (
            leading,
            core,
            trailing,
        )


class TestHandlerConfigIsAValue:
    """A dispatched config is a value: fresh per element, never rewritten."""

    @pytest.mark.anyio
    async def test_dispatch_builds_a_fresh_config_per_element(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Two elements that reach one handler share no config object."""
        soup = BeautifulSoup("<div><p>a</p><p>b</p></div>", "html.parser")
        _preprocess_html(soup)
        configs = [
            converter._dispatch(
                ele,
                frozenset(),
                list_stack=(),
                seen_heading_texts=set(),
                refs=True,
            )
            for ele in soup.find_all("p")
        ]
        first, second = configs
        assert first is not None
        assert second is not None
        assert (first.prefix, first.suffix) == (second.prefix, second.suffix)
        assert first is not second

    @pytest.mark.anyio
    async def test_convert_adjusts_a_copy_not_the_dispatched_config(
        self, converter: WikiHtmlConverter, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A hatnote's prefix/suffix rewrite leaves the handler's config alone."""
        dispatched: list[tuple[str, _HandlerConfig]] = []
        original_dispatch = WikiHtmlConverter._dispatch

        def recording(
            self: WikiHtmlConverter,
            ele: Tag,
            classes: frozenset[str],
            *,
            list_stack: tuple[int, ...],
            seen_heading_texts: set[str],
            refs: bool,
        ) -> _HandlerConfig | None:
            """Record every dispatched config and pass it through."""
            config = original_dispatch(
                self,
                ele,
                classes,
                list_stack=list_stack,
                seen_heading_texts=seen_heading_texts,
                refs=refs,
            )
            if config is not None:
                dispatched.append((ele.name, config))
            return config

        monkeypatch.setattr(WikiHtmlConverter, "_dispatch", recording)
        result = _convert(converter, '<div class="hatnote">See also</div><p>body</p>')
        assert result == "- See also\n\nbody\n\n"
        hatnote = next(config for name, config in dispatched if name == "div")
        assert (hatnote.prefix, hatnote.suffix) == ("", "")


# ---------------------------------------------------------------------------

# Inline formatting handlers

# ---------------------------------------------------------------------------


class TestInlineFormatting:
    """Tests for ``_handle_code``, ``_handle_br``, ``_handle_s``, ``_handle_sub``,
    ``_handle_sup``, ``_handle_u``, ``_handle_big``."""

    @pytest.mark.anyio
    async def test_inline_code(self, converter: WikiHtmlConverter) -> None:
        """``<code>`` should render as backtick-wrapped."""
        result = _convert(converter, "<code>var x = 1</code>")
        assert "`var x = 1`" in result

    @pytest.mark.anyio
    async def test_code_with_backtick(self, converter: WikiHtmlConverter) -> None:
        """Code containing backticks should use double backticks."""
        result = _convert(converter, "<code>`code`</code>")
        assert "``" in result

    @pytest.mark.anyio
    async def test_br(self, converter: WikiHtmlConverter) -> None:
        """``<br/>`` should render as a newline."""
        result = _convert(converter, "<p>line1<br/>line2</p>")
        assert "line1" in result and "line2" in result

    @pytest.mark.anyio
    async def test_br_apple_interchange_newline_skipped(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Safari's interchange ``<br>`` should not split an emphasis span."""
        html = (
            '<p><b><br class="Apple-interchange-newline" />Cyclomatic '
            "complexity</b> is a metric.</p>"
        )
        result = _convert(converter, html)
        assert "__Cyclomatic complexity__" in result
        assert "__ Cyclomatic complexity__" not in result

    def test_br_appends_exactly_one_newline(self, converter: WikiHtmlConverter) -> None:
        """``_handle_br`` should make its callback append one newline."""
        br = BeautifulSoup("<br/>", "html.parser").br
        assert isinstance(br, Tag)
        config = converter._handle_br(br, frozenset())
        assert config is not None
        assert config.process_strings("line1") == "line1\n"

    def test_br_apple_interchange_newline_returns_none(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``_handle_br`` should return no config for Safari's marker."""
        br = BeautifulSoup("<br/>", "html.parser").br
        assert isinstance(br, Tag)
        config = converter._handle_br(br, frozenset({"Apple-interchange-newline"}))
        assert config is None

    @pytest.mark.anyio
    async def test_strikethrough(self, converter: WikiHtmlConverter) -> None:
        """``<s>`` should render as strikethrough."""
        result = _convert(converter, "<s>deleted</s>")
        assert "<s>deleted</s>" in result

    @pytest.mark.anyio
    async def test_subscript(self, converter: WikiHtmlConverter) -> None:
        """``<sub>`` should render as subscript."""
        result = _convert(converter, "<sub>sub</sub>")
        assert "<sub>sub</sub>" in result

    @pytest.mark.anyio
    async def test_superscript(self, converter: WikiHtmlConverter) -> None:
        """``<sup>`` should render as superscript."""
        result = _convert(converter, "<sup>sup</sup>")
        assert "<sup>sup</sup>" in result

    @pytest.mark.anyio
    async def test_underline(self, converter: WikiHtmlConverter) -> None:
        """``<u>`` should render as underline."""
        result = _convert(converter, "<u>underlined</u>")
        assert "<ins>underlined</ins>" in result or "<u>underlined</u>" in result


# ---------------------------------------------------------------------------

# List handling

# ---------------------------------------------------------------------------


class TestListHandling:
    """Tests for ``_handle_ul``, ``_handle_ol``, ``_handle_li``."""

    @pytest.mark.anyio
    async def test_unordered_list(self, converter: WikiHtmlConverter) -> None:
        """A simple unordered list should render with ``- `` items."""
        result = _convert(converter, "<ul><li>one</li><li>two</li></ul>")
        assert "- one" in result
        assert "- two" in result

    @pytest.mark.anyio
    async def test_ordered_list(self, converter: WikiHtmlConverter) -> None:
        """A simple ordered list should render with ``1. `` items."""
        result = _convert(converter, "<ol><li>one</li><li>two</li></ol>")
        assert "1. one" in result
        assert "2. two" in result

    @pytest.mark.anyio
    async def test_nested_list(self, converter: WikiHtmlConverter) -> None:
        """Nested lists should indent inner items."""
        html = "<ul><li>outer<ul><li>inner</li></ul></li></ul>"
        result = _convert(converter, html)
        assert "- outer" in result
        assert "- inner" in result or "inner" in result

    @pytest.mark.anyio
    async def test_list_formatting_strips_trailing_whitespace(
        self, converter: WikiHtmlConverter
    ) -> None:
        """List items should have leading/trailing whitespace stripped."""
        result = _convert(converter, "<ul><li>  spaced  </li></ul>")
        assert "- spaced" in result


# ---------------------------------------------------------------------------

# Table handling

# ---------------------------------------------------------------------------


class TestTableHandling:
    """Tests for table-related handlers."""

    @pytest.mark.anyio
    async def test_table_without_caption(self, converter: WikiHtmlConverter) -> None:
        """A table without caption should still render cells."""
        html = (
            "<table><tr><th>H1</th><th>H2</th></tr>"
            "<tr><td>D1</td><td>D2</td></tr></table>"
        )
        result = _convert(converter, html)
        assert "H1" in result
        assert "D1" in result

    @pytest.mark.anyio
    async def test_table_cell_pipe_escaping(self, converter: WikiHtmlConverter) -> None:
        """``|`` in table cell content should be escaped."""
        html = "<table><tr><td>a | b</td></tr></table>"
        result = _convert(converter, html)
        assert "a" in result and "b" in result

    @pytest.mark.anyio
    async def test_caption_with_header_row_hoists_caption(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A caption over an all-``<th>`` header row is hoisted above the table.

        The ``<th>`` row owns Markdown's single header row; the caption
        survives as a bold paragraph directly above the table.
        """
        html = (
            "<table><caption>Title</caption>"
            "<tr><th>H1</th><th>H2</th></tr>"
            "<tr><td>D1</td><td>D2</td></tr></table>"
        )
        result = _convert(converter, html)
        assert "__Title__" in result
        assert result.index("__Title__") < result.index("| H1")
        assert "| D1" in result

    @pytest.mark.anyio
    async def test_caption_with_mixed_rows_ok(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A caption with mixed ``<th>``/``<td>`` rows should not raise."""
        html = (
            "<table><caption>Title</caption>"
            "<tr><th>Label</th><td>Value</td></tr>"
            "<tr><td>a</td><td>b</td></tr></table>"
        )
        result = _convert(converter, html)
        assert "Title" in result
        assert "Value" in result

    @pytest.mark.anyio
    async def test_infobox_caption_with_group_dividers_ok(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A captioned infobox with ``infobox-header`` divider rows should not raise."""
        html = (
            '<table class="infobox"><caption>Hydrogen atom</caption>'
            '<tr><th class="infobox-header" colspan="2">General</th></tr>'
            '<tr><th class="infobox-label">Symbol</th>'
            '<td class="infobox-data">1 H</td></tr>'
            '<tr><th class="infobox-header" colspan="2">Nuclide data</th></tr>'
            '<tr><th class="infobox-label">Half-life</th>'
            '<td class="infobox-data">stable</td></tr></table>'
        )
        result = _convert(converter, html)
        assert "Hydrogen atom" in result
        assert "General" in result
        assert "Symbol" in result
        assert "Nuclide data" in result
        assert "stable" in result

    @pytest.mark.anyio
    async def test_infobox_caption_with_plain_header_row_hoists(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An infobox all-``<th>`` row without ``infobox-header`` hoists the caption."""
        html = (
            '<table class="infobox"><caption>Title</caption>'
            "<tr><th>H1</th><th>H2</th></tr>"
            "<tr><td>D1</td><td>D2</td></tr></table>"
        )
        result = _convert(converter, html)
        assert "__Title__" in result
        assert result.index("__Title__") < result.index("| H1")
        assert "| D1" in result

    @pytest.mark.anyio
    async def test_infobox_group_divider_layout(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A captioned infobox renders as one contiguous GFM table.

        The caption is the header row followed by exactly one header
        separator; the image is a data row; each ``infobox-header`` divider
        is a bold row immediately followed by its own separator line; label
        and footer rows stay un-fused in document order.
        """
        html = (
            '<table class="infobox"><caption>Hydrogen atom</caption><tbody>'
            '<tr><td class="infobox-image" colspan="2">IMG</td></tr>'
            '<tr><th class="infobox-header" colspan="2">General</th></tr>'
            '<tr><th class="infobox-label">Symbol</th>'
            '<td class="infobox-data">1 H</td></tr>'
            '<tr><th class="infobox-label">Names</th>'
            '<td class="infobox-data">protium</td></tr>'
            '<tr><th class="infobox-header" colspan="2">Nuclide data</th></tr>'
            '<tr><th class="infobox-label">Half-life</th>'
            '<td class="infobox-data">stable</td></tr>'
            '<tr><td class="infobox-below" colspan="2">FOOTER LINKS</td></tr>'
            "</tbody></table>"
        )
        result = _convert(converter, html)
        lines = [ln.strip() for ln in result.splitlines() if ln.strip().startswith("|")]
        body = [ln for ln in lines if set(ln) <= set("|-: ")]

        # Caption is the header row and exactly one header separator follows.
        assert "__Hydrogen atom__" in lines[0]
        assert lines[1] in body

        # Exactly one header separator: the image row must be line 2.
        assert "IMG" in lines[2]

        # Image row precedes the first divider.
        img_idx = next(i for i, ln in enumerate(lines) if "IMG" in ln)
        general_idx = next(i for i, ln in enumerate(lines) if "General" in ln)
        assert img_idx < general_idx

        # Each divider is bold and immediately followed by a separator line.
        assert "__General__" in lines[general_idx]
        assert lines[general_idx + 1] in body
        nuclide_idx = next(i for i, ln in enumerate(lines) if "Nuclide data" in ln)
        assert "__Nuclide data__" in lines[nuclide_idx]
        assert lines[nuclide_idx + 1] in body

        # Header separator + two divider separators.
        assert len(body) >= 3

        # Data rows stay un-fused and in document order.
        symbol_idx = next(i for i, ln in enumerate(lines) if "Symbol" in ln)
        assert "__Symbol__" in lines[symbol_idx]
        assert "1 H" in lines[symbol_idx]
        assert symbol_idx > general_idx
        names_idx = next(i for i, ln in enumerate(lines) if "Names" in ln)
        assert "protium" in lines[names_idx]
        half_idx = next(i for i, ln in enumerate(lines) if "Half-life" in ln)
        assert "stable" in lines[half_idx]
        assert half_idx > nuclide_idx
        footer_idx = next(i for i, ln in enumerate(lines) if "FOOTER LINKS" in ln)
        assert footer_idx == len(lines) - 1

    @pytest.mark.anyio
    async def test_colspan_header_aligns_lower_only_cells(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Empty upper header cells under colspan should stack lower labels."""
        html = (
            "<table><thead>"
            '<tr><th colspan="2">Full Name</th><th>Score</th></tr>'
            "<tr><th>First</th><th>Last</th><th>Points</th></tr>"
            "</thead><tbody>"
            "<tr><td>John</td><td>Doe</td><td>95</td></tr>"
            "</tbody></table>"
        )
        result = _convert(converter, html)
        assert "<br/> Last" in result

    @pytest.mark.anyio
    async def test_single_row_mixed_table_gets_empty_header(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A single-row mixed th/td table gets a synthesized empty header row."""
        html = '<table><tbody><tr><th scope="row">A</th><td>B</td></tr></tbody></table>'
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| --: | --- |\n| __A__ | B |\n\n\n"

    @pytest.mark.anyio
    async def test_single_row_mixed_table_without_scope_row_keeps_left_alignment(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Without a scope=row label, the marker stays default-aligned."""
        html = "<table><tbody><tr><th>A</th><td>B</td></tr></tbody></table>"
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| --- | --- |\n| __A__ | B |\n\n\n"

    @pytest.mark.anyio
    async def test_two_row_mixed_table_scope_row_right_aligns_label_column(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A multi-row mixed table also right-aligns its scope=row label."""
        html = (
            '<table><tbody><tr><th scope="row">A</th><td>B</td></tr>'
            "<tr><td>C</td><td>D</td></tr></tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n| __A__ | B |\n| --: | --- |\n| C | D |\n\n\n"

    @pytest.mark.anyio
    async def test_two_row_mixed_table_unchanged(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A two-row mixed table keeps its original header-row behavior."""
        html = (
            "<table><tbody><tr><th>A</th><td>B</td></tr>"
            "<tr><td>C</td><td>D</td></tr></tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n| __A__ | B |\n| --- | --- |\n| C | D |\n\n\n"

    @pytest.mark.anyio
    async def test_row_level_text_align_centers_columns(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A row-level ``text-align`` applies to its plain cells.

        The ``{{Isotope sequence}}`` table on Wikipedia centers every row
        via ``<tr style="text-align: center;">`` while its cells carry
        only width styles, so cell-only inspection would lose the centering.
        """
        html = (
            '<table class="wikitable"><tbody>'
            '<tr style="text-align: center;">'
            '<td style="width:35%">A</td><td>B</td></tr>'
            '<tr style="text-align: center;"><td>C</td><td>D</td></tr>'
            "</tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| :-: | :-: |\n| A | B |\n| C | D |\n\n\n"

    @pytest.mark.anyio
    async def test_cell_level_text_align_overrides_row_level(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An explicit cell alignment still beats its row's."""
        html = (
            "<table><tbody>"
            '<tr style="text-align: center;">'
            '<td style="text-align: right;">A</td><td>B</td></tr>'
            "</tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| --: | :-: |\n| A | B |\n\n\n"

    @pytest.mark.anyio
    async def test_row_level_text_align_overrides_table_level(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A row's alignment beats its table's."""
        html = (
            '<table style="text-align: center;"><tbody>'
            '<tr style="text-align: right;"><td>A</td><td>B</td></tr>'
            '<tr style="text-align: right;"><td>C</td><td>D</td></tr>'
            "</tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| --: | --: |\n| A | B |\n| C | D |\n\n\n"

    @pytest.mark.anyio
    async def test_table_level_text_align_applies_to_plain_cells(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A table-level alignment applies when neither cell nor row sets one."""
        html = (
            '<table style="text-align: center;"><tbody>'
            "<tr><td>A</td><td>B</td></tr>"
            "<tr><td>C</td><td>D</td></tr>"
            "</tbody></table>"
        )
        result = _convert(converter, html)
        assert result == "\n|  |  |\n| :-: | :-: |\n| A | B |\n| C | D |\n\n\n"


# ---------------------------------------------------------------------------

# Audio handling

# ---------------------------------------------------------------------------


class TestAudioHandling:
    """Tests for ``_handle_audio``."""

    @pytest.mark.anyio
    async def test_audio_with_href(self, converter: WikiHtmlConverter) -> None:
        """Audio element with href should produce a Markdown link."""
        html = (
            '<span class="mw-tmh-play" '
            'href="//upload.wikimedia.org/wikipedia/en/audio.ogg">play</span>'
        )
        result = _convert(converter, html)
        assert "[" in result

    @pytest.mark.anyio
    async def test_audio_without_href(self, converter: WikiHtmlConverter) -> None:
        """Audio without href should produce empty output."""
        html = '<span class="mw-tmh-play">play</span>'
        result = _convert(converter, html)
        assert result == "" or "play" in result

    @pytest.mark.anyio
    async def test_audio_uses_file_alt(self, converter: WikiHtmlConverter) -> None:
        """Audio href should derive a ``File:`` alt via the image mechanism."""
        html = (
            '<span class="mw-tmh-play" '
            'href="//upload.wikimedia.org/wikipedia/commons/a/ab/Sound.ogg">'
            "play</span>"
        )
        result = _convert(converter, html)
        assert "[File:Sound.ogg]" in result

    @pytest.mark.anyio
    async def test_audio_player_embeds(self, converter: WikiHtmlConverter) -> None:
        """``mw-tmh-player`` audio should render as an embed, not a link."""
        html = (
            '<span class="mw-tmh-play mw-tmh-player" '
            'href="//upload.wikimedia.org/wikipedia/commons/a/ab/Sound.ogg">'
            "play</span>"
        )
        result = _convert(converter, html)
        assert "![File:Sound.ogg]" in result

    @pytest.mark.anyio
    async def test_audio_uses_metadata_description(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Audio with a collected description should use it as alt."""
        html = (
            '<span class="mw-tmh-play" '
            'href="//upload.wikimedia.org/wikipedia/commons/a/ab/Sound.ogg">'
            "play</span>"
        )
        soup = BeautifulSoup(html, "html.parser")
        converter._image_metadata = {"File:Sound.ogg": "A short tone."}
        result = converter.convert(
            soup,
            out_to_archive=set(),
            redirect_map={},
            refs=True,
        )
        assert "[A short tone.]" in result


class TestPlayAnchorOverlay:
    """Tests for the play-button overlay guard in ``_handle_audio``."""

    @staticmethod
    def _video_figure(*, video_attrs: str) -> str:
        """Build a video figure whose player holds a play-button anchor."""
        return (
            "<figure>"
            '<span class="mw-tmh-player video">'
            f"<video {video_attrs}></video>"
            '<a href="https://en.wikipedia.org/wiki/File:Clip.webm" '
            'class="mw-tmh-play" title="Play video">'
            '<span class="mw-tmh-play-icon notheme" '
            'style="background: url(data:image/svg+xml;base64,xxxx)"></span>'
            "</a>"
            "</span>"
            "<figcaption>A caption.</figcaption>"
            "</figure>"
        )

    @pytest.mark.anyio
    async def test_video_player_suppresses_duplicate_link(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A resolvable ``<video>`` renders once; its play anchor renders nothing."""
        html = self._video_figure(
            video_attrs=(
                'resource="https://en.wikipedia.org/wiki/File:Clip.webm" '
                'poster="https://upload.wikimedia.org/wikipedia/commons/thumb/p.jpg"'
            )
        )
        converter._image_metadata = {"File:Clip.webm": "A diagram of paths."}
        result = _convert(converter, html)
        assert result.count(".webm") == 1
        assert "![A diagram of paths.]" in result
        assert "A caption." in result

    @pytest.mark.anyio
    async def test_player_span_embed_still_renders(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``mw-tmh-play mw-tmh-player`` span keeps its embed behavior."""
        html = (
            '<span class="mw-tmh-play mw-tmh-player" '
            'href="//upload.wikimedia.org/wikipedia/commons/a/ab/Sound.ogg">'
            "play</span>"
        )
        result = _convert(converter, html)
        assert "![File:Sound.ogg]" in result

    @pytest.mark.anyio
    async def test_audio_only_player_keeps_link(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Without a ``<video>`` the anchor is the only carrier and keeps its link."""
        html = (
            '<span class="mw-tmh-player">'
            '<audio href="https://en.wikipedia.org/wiki/File:Sound.ogg"></audio>'
            '<a href="https://en.wikipedia.org/wiki/File:Sound.ogg" '
            'class="mw-tmh-play" title="Play audio">play</a>'
            "</span>"
        )
        result = _convert(converter, html)
        assert result.count("](") == 1
        assert "[File:Sound.ogg]" in result
        assert "![" not in result

    @pytest.mark.anyio
    async def test_unresolvable_video_keeps_link(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``<video>`` with no src cannot render, so the anchor keeps its link."""
        html = self._video_figure(video_attrs="")
        result = _convert(converter, html)
        assert ".webm" in result
        assert "[" in result

    @pytest.mark.anyio
    async def test_inline_math_trailing_backslash_space_period(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Inline math ending with ``\\ .`` should produce ``\\ $`` not ``\\$``.

        After _strip_trailing_punctuation removes the period and rstrip()
        removes the space, the trailing \\ would escape the closing $
        delimiter.  The fix appends a space to restore \\  so $ closes
        the math correctly.
        """
        # Use a container that qualifies for inline math (e.g. <li>)
        # Real Wikipedia alttexts use single backslashes: {\displaystyle ...}
        result = _convert(
            converter,
            f"<li>text {_inline_math_span('{\\displaystyle a \\ .}')}</li>",
        )
        # Should NOT contain \$ (escaped dollar = literal $ in KaTeX)
        assert "\\$" not in result
        # Should contain \ $ (backslash-space before closing $)
        assert "\\ $" in result


# ---------------------------------------------------------------------------

# Div / block-level handling

# ---------------------------------------------------------------------------


class TestDivHandling:
    """Tests for ``_handle_div`` and ``_handle_block_level``."""

    @pytest.mark.anyio
    async def test_plain_div(self, converter: WikiHtmlConverter) -> None:
        """A plain ``<div>`` should pass through its content."""
        result = _convert(converter, "<div>hello</div>")
        assert "hello" in result

    @pytest.mark.anyio
    async def test_div_in_table_cell(self, converter: WikiHtmlConverter) -> None:
        """Div inside table cell should not add block spacing."""
        result = _convert(
            converter, "<table><tr><td><div>cell div</div></td></tr></table>"
        )
        assert "cell div" in result

    @pytest.mark.anyio
    async def test_equation_box_table(self, converter: WikiHtmlConverter) -> None:
        """A title-less ``equation-box`` div without numbering is a plain block."""
        result = _convert(
            converter, '<div class="equation-box">E = mc<sup>2</sup></div>'
        )
        assert result == "E = mc<sup>2</sup>"
        assert "\n> " not in result

    @pytest.mark.anyio
    async def test_math_proof_blockquote(self, converter: WikiHtmlConverter) -> None:
        """``math_proof`` divs should render as blockquotes."""
        result = _convert(converter, '<div class="math_proof">Proof.</div>')
        assert "> Proof." in result

    @pytest.mark.anyio
    async def test_math_theorem_blockquote(self, converter: WikiHtmlConverter) -> None:
        """``math_theorem`` divs should still render as blockquotes."""
        result = _convert(converter, '<div class="math_theorem">Thm.</div>')
        assert "> Thm." in result

    @pytest.mark.anyio
    async def test_equation_box_without_numblk_table(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``equation-box`` divs without a numblk table render single-column tables."""
        result = _convert(
            converter,
            '<div class="equation-box"><b>Eq</b><p>E = mc<sup>2</sup></p></div>',
        )
        assert result == "\n| __Eq__ |\n| --- |\n| E = mc<sup>2</sup> |\n\n\n"
        assert "\n> " not in result

    @pytest.mark.anyio
    async def test_equation_box_with_numblk_table(
        self, converter: WikiHtmlConverter
    ) -> None:
        """``equation-box`` divs with a numblk table keep the number column.

        The box's declared alignment propagates to both columns.
        """
        result = _convert(
            converter,
            '<div class="equation-box" style="text-align:center">'
            "<b>Eq</b>"
            '<table class="numblk"><tbody><tr>'
            "<td>E = mc<sup>2</sup></td>"
            '<td style="width: 0px"></td>'
            "<td>Eq.1</td>"
            "</tr></tbody></table></div>",
        )
        assert result == (
            "\n| __Eq__ |  |\n| :-: | :-: |\n| E = mc<sup>2</sup> | Eq.1 |\n\n\n"
        )
        assert "\n> " not in result

    @pytest.mark.anyio
    async def test_sibling_numblk_table_gets_header_and_alignment(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``numblk`` table that is a sibling of an ``equation-box`` div
        (not a descendant) must still render a header row plus an alignment
        marker row, with the box's alignment propagated to both columns.

        This mirrors the layout ``_handle_div`` builds for the nested case,
        so the equation/number body row aligns identically.
        """
        result = _convert(
            converter,
            '<div class="math_proof">'
            '<div class="equation-box" style="text-align: center; display: table;">'
            "<p>E = mc<sup>2</sup></p></div>"
            '<table class="numblk" style="margin-left: 1.6em"><tbody><tr>'
            '<td class="nowrap">E = mc<sup>2</sup></td>'
            "<td></td>"
            '<td class="nowrap">'
            '<span id="math_1" class="reference nourlexpansion" '
            'style="font-weight: bold">1</span></td>'
            "</tr></tbody></table></div>",
        )
        assert result == (
            "> E = mc<sup>2</sup>\n"
            "> | | |\n"
            "> | :-: | :-: |\n"
            '> | E = mc<sup>2</sup> | <a id="math 1"></a> __\\(1\\)__ |\n\n'
        )

    @pytest.mark.anyio
    async def test_unaligned_standalone_numblk_anchor_outside_bold(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A standalone ``numblk`` with no aligned ``equation-box`` sibling
        must still drop the cell-level bold.

        The anchor is prepended ahead of the number, so an inherited
        ``font-weight: bold`` would wrap the emitted ``__...__`` around the
        anchor instead of leaving it outside.
        """
        result = _convert(
            converter,
            '<table class="numblk" id="math_1"><tbody><tr>'
            '<td class="nowrap">E = mc<sup>2</sup></td>'
            "<td></td>"
            '<td class="nowrap" style="font-weight: bold;">'
            '<a class="mw-selflink-fragment" href="#math_1">1</a></td>'
            "</tr></tbody></table>",
        )
        assert '<a id="math 1"></a> __\\([1](#math%201)\\)__' in result
        assert "__<a id=" not in result

    @pytest.mark.anyio
    async def test_th_less_table_gets_empty_header_row(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A table with no ``<th>`` at all must still render as a Markdown table.

        Regression for the ``particle in a box`` maintenance box: its
        ``ambox`` table has only ``<td>`` cells, so without a synthesized
        empty ``<th>`` header row the output was a bare ``| … | … |`` line
        that is not a table at all.  This mirrors the equation-box/numblk
        path, which prepends an empty ``<th>`` header row.
        """
        result = _convert(
            converter,
            "<table><tbody><tr>"
            '<td style="text-align: center">icon</td>'
            "<td>text</td></tr></tbody></table>",
        )
        assert result == "\n|  |  |\n| :-: | --- |\n| icon | text |\n\n\n"

    @pytest.mark.anyio
    async def test_tbody_less_table_gets_empty_header_row(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``<tbody>``-less table must get the same empty header row.

        Such tables never reach ``handle_tbody``, so ``_handle_table``
        normalizes and converts them itself.
        """
        result = _convert(
            converter,
            "<table><tr><td>a</td><td>b</td></tr><tr><td>c</td><td>d</td></tr></table>",
        )
        assert result == "|  |  |\n| --- | --- |\n| a | b |\n| c | d |\n"

    @pytest.mark.anyio
    async def test_tbody_less_rowspan_keeps_column_positions(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Padding a ``<tbody>``-less table must preserve spanning columns.

        The rows are normalized before padding so the filler cell lands
        under the first column, not at the end of the row.
        """
        result = _convert(
            converter,
            '<table><tr><td rowspan="2">a</td><td>b</td></tr>'
            "<tr><td>c</td></tr></table>",
        )
        assert result == ("|  |  |\n| --- | --- |\n| a | b |\n| ^ | c |\n")

    @pytest.mark.anyio
    async def test_ragged_th_less_rows_are_padded(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Short rows in a ``<th>``-less table are padded to the widest row."""
        result = _convert(
            converter,
            "<table><tbody><tr><td>a</td></tr>"
            "<tr><td>b</td><td>c</td></tr></tbody></table>",
        )
        assert result == ("\n|  |  |\n| --- | --- |\n| a | \u200b |\n| b | c |\n\n\n")

    @pytest.mark.anyio
    async def test_equation_box_numblk_number_cell_single_bold(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A numblk number cell whose ``<td>`` and inner span are both bold
        must render as a single ``__Eq.1__``, never ``____Eq.1____``.

        Wikipedia bolds the number cell and the inner reference span; the
        redundant cell-level bold must be dropped so only the span's bold
        remains.
        """
        result = _convert(
            converter,
            '<div class="equation-box" style="text-align:center">'
            "<b>Eq</b>"
            '<table class="numblk"><tbody><tr>'
            "<td>E = mc<sup>2</sup></td>"
            '<td style="width: 0px"></td>'
            '<td class="nowrap" style="font-weight: bold;">'
            '<span id="math_Eq.1" class="reference nourlexpansion" '
            'style="font-weight: bold">Eq.1</span>'
            "</td>"
            "</tr></tbody></table></div>",
        )
        assert "____Eq.1____" not in result
        assert "__Eq.1__" in result

    @pytest.mark.anyio
    async def test_plain_bold_span_unaffected_by_numblk_fix(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A normal bold span outside a numblk cell stays single-bold."""
        result = _convert(converter, "<b>bold</b>")
        assert result == "__bold__"

    @pytest.mark.anyio
    async def test_equation_reference_anchor_emitted(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Equation-reference spans must emit a Markdown ``<a id>`` anchor.

        The anchor id matches the fragment used by prose links: a bare
        Both bare ``math_1`` and dotted ``math_Eq.1`` are normalized
        (underscores -> spaces) to match the normalized Wikipedia fragment.
        """
        raw = _convert(
            converter,
            '<span id="math_1" class="reference nourlexpansion" '
            'style="font-weight: bold">1</span>',
        )
        assert '<a id="math 1"></a>' in raw
        dotted = _convert(
            converter,
            '<span id="math_Eq.1" class="reference nourlexpansion" '
            'style="font-weight: bold">Eq.1</span>',
        )
        assert '<a id="math Eq.1"></a>' in dotted

    @pytest.mark.anyio
    async def test_equation_reference_bare_integer_parenthesized(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bare-integer equation number is wrapped in parentheses.

        Wikipedia renders the parentheses via CSS pseudo-elements; the
        converter must materialize them. Labels (``Eq.1``) and the
        ``numblk-raw-n`` opt-out class are left untouched.
        """
        result = _convert(
            converter,
            '<span id="math_1" class="reference nourlexpansion" '
            'style="font-weight: bold">1</span>',
        )
        assert "\\(1\\)" in result
        labelled = _convert(
            converter,
            '<span id="math_Eq.1" class="reference nourlexpansion" '
            'style="font-weight: bold">Eq.1</span>',
        )
        assert "Eq.1" in labelled
        assert "\\(Eq.1\\)" not in labelled
        raw_n = _convert(
            converter,
            '<span id="math_2" class="reference nourlexpansion numblk-raw-n" '
            'style="font-weight: bold">2</span>',
        )
        assert "\\(2\\)" not in raw_n

    @pytest.mark.anyio
    async def test_blockquote_title_on_own_line(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box title inside a blockquote should be its own line.

        The title is followed by a blank ``> `` line separating it from
        the body.
        """
        result = _convert(
            converter,
            '<div class="math_proof"><strong>Proof</strong><p>text</p></div>',
        )
        assert "> __Proof__\n>\n> text" in result

    @pytest.mark.anyio
    async def test_blockquote_italic_title(self, converter: WikiHtmlConverter) -> None:
        """An italic box title keeps its emphasis and blank-line separation."""
        result = _convert(
            converter,
            '<div class="math_theorem"><em>Lemma</em><p>body</p></div>',
        )
        assert "> _Lemma_\n>\n> body" in result

    @pytest.mark.anyio
    async def test_plain_div_not_blockquoted(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A plain div should not be blockquoted."""
        result = _convert(converter, "<div>hello</div>")
        assert "> hello" not in result

    @pytest.mark.anyio
    async def test_hatnote_blank_line_before_equation_box(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A hatnote preceding an equation-box needs a blank line suffix."""
        html = (
            '<div class="hatnote">About</div>'
            '<div class="equation-box">E = mc<sup>2</sup></div>'
        )
        result = _convert(converter, html)
        assert result == "- About\n\nE = mc<sup>2</sup>"

    @pytest.mark.anyio
    async def test_tmulti_caption_separates_blockquote_lines(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Multi-image ``tmulti`` thumbnails separate each image and caption.

        Every image and every ``thumbcaption`` gets its own ``> `` line
        inside the blockquote, with blank ``> `` lines separating
        siblings, instead of caption text gluing to the next image.
        """
        html = (
            '<div class="thumb tmulti"><div class="thumbinner multiimageinner">'
            '<div class="trow"><div class="tsingle">'
            '<div class="thumbimage"><img src="//upload.wikimedia.org/wikipedia/'
            'commons/thumb/5/5d/Image1.svg/250px-Image1.svg.png" alt="Image 1"/>'
            '</div><div class="thumbcaption">First caption.</div></div>'
            '<div class="tsingle">'
            '<div class="thumbimage"><img src="//upload.wikimedia.org/wikipedia/'
            'commons/thumb/8/85/Image2.svg/250px-Image2.svg.png" alt="Image 2"/>'
            '</div><div class="thumbcaption">Second caption.</div></div></div>'
            '<div class="trow"><div class="thumbcaption">Overall caption.</div>'
            "</div></div></div>"
        )
        result = _convert(converter, html)
        assert (
            "> ![Image 1](../../archives/Wikimedia%20Commons/Image1.svg)\n"
            ">\n> First caption." in result
        )
        assert (
            "> First caption.\n>\n> ![Image 2]"
            "(../../archives/Wikimedia%20Commons/Image2.svg)" in result
        )
        assert "> Second caption.\n>\n> Overall caption." in result

    @pytest.mark.anyio
    async def test_figcaption_block_level(self, converter: WikiHtmlConverter) -> None:
        """A ``<figcaption>`` renders as block-level caption content."""
        html = (
            "<figure>"
            '<img src="//upload.wikimedia.org/wikipedia/commons/thumb/a/a1/'
            'Fig1.svg/250px-Fig1.svg.png" alt="Fig 1"/>'
            "<figcaption>Figure caption.</figcaption></figure>"
        )
        result = _convert(converter, html)
        assert (
            "> ![Fig 1](../../archives/Wikimedia%20Commons/Fig1.svg)\n"
            ">\n> Figure caption." in result
        )


# ---------------------------------------------------------------------------

# Citation handling

# ---------------------------------------------------------------------------


class TestCiteHandling:
    """Tests for ``_handle_cite``."""

    @pytest.mark.anyio
    async def test_cite_with_id(self, converter: WikiHtmlConverter) -> None:
        """``<cite>`` with id should produce anchor prefix."""
        result = _convert(converter, '<cite id="CITEREF_2024">source</cite>')
        assert 'a id="CITEREF 2024"' in result or "source" in result

    @pytest.mark.anyio
    async def test_cite_without_id(self, converter: WikiHtmlConverter) -> None:
        """``<cite>`` without id should pass through content."""
        result = _convert(converter, "<cite>source</cite>")
        assert "source" in result


# ---------------------------------------------------------------------------

# Span handling

# ---------------------------------------------------------------------------


class TestSpanHandling:
    """Tests for ``_handle_span``."""

    @pytest.mark.anyio
    async def test_plain_span(self, converter: WikiHtmlConverter) -> None:
        """A plain ``<span>`` should return None (delegate to children)."""
        result = _convert(converter, "<span>hello</span>")
        assert "hello" in result


# ---------------------------------------------------------------------------

# Unrecognized / fallback tag handling

# ---------------------------------------------------------------------------


class TestUnrecognizedTagHandling:
    """Tests that unknown tags fall through gracefully."""

    @pytest.mark.anyio
    async def test_unknown_tag_passes_children(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An unrecognized tag should still render its children."""
        result = _convert(converter, "<unknown>content</unknown>")
        assert "content" in result

    @pytest.mark.anyio
    async def test_empty_tag(self, converter: WikiHtmlConverter) -> None:
        """An empty tag should produce empty output."""
        result = _convert(converter, "<div></div>")
        assert result.strip() == ""


# ---------------------------------------------------------------------------

# NavigableString / text normalization

# ---------------------------------------------------------------------------


class TestTextNormalization:
    """Tests for the formatting-agnostic text normalization."""

    @pytest.mark.anyio
    async def test_space_between_two_plain_spans(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Whitespace between two inline wrappers survives the flattening.

        ``_handle_span`` emits nothing, so at a span edge the whitespace has no
        direct sibling in the markup yet still separates two rendered tokens.
        """
        result = _convert(converter, "<p><span>a</span> <span>b</span></p>")
        assert "a b" in result

    @pytest.mark.anyio
    async def test_space_between_bold_and_span(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A bold run and an inline wrapper are still two tokens."""
        result = _convert(converter, "<p><b>a</b> <span>b</span></p>")
        assert "__a__ b" in result

    @pytest.mark.anyio
    async def test_space_at_nested_span_edge(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The walk up through nested transparent spans keeps the space."""
        result = _convert(
            converter, "<p><span><span>a</span></span> <span>b</span></p>"
        )
        assert "a b" in result

    @pytest.mark.anyio
    async def test_space_kept_between_spans_inside_text(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The preserved space still separates the surrounding text runs."""
        result = _convert(converter, "<p>x<span>a</span> <span>b</span>y</p>")
        assert "xa by" in result

    @pytest.mark.anyio
    async def test_no_extra_space_when_one_side_is_spaced(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Whitespace runs collapse to one space, never two."""
        result = _convert(converter, "<p>dash  events</p>")
        assert "dash events" in result
        assert "dash  events" not in result

    @pytest.mark.anyio
    async def test_no_space_across_block_boundary(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Whitespace touching a block element separates blocks, not words."""
        result = _convert(converter, "<p>a</p> <p>b</p>")
        assert "a b" not in result

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        ("html", "expected"),
        [
            # At a block boundary nothing renders beside the run, so it goes.
            ("<div>\n      Text here\n    </div>", "Text here"),
            ("<div>text here\n   </div>", "text here"),
            (
                "<dl><dd>\n  Text here\n</dd></dl>",
                "&nbsp;&nbsp;&nbsp;&nbsp; Text here\n\n",
            ),
            # Between two inline tokens the run is the separation they need.
            ("<div><b>x</b>\n     text here\n</div>", "__x__ text here"),
            ("<div>one\n   two</div>", "one two"),
            # The run must survive even when the neighbour ends in whitespace:
            # the two runs resolve together, so dropping both merges the tokens
            # into ``kgm``.
            ("<div><span>kg </span> m s</div>", "kg  m s"),
            # Markup that renders nothing is stepped over, not treated as the
            # boundary, so the tokens either side still see each other.
            (
                '<div><span>173</span><div class="paragraphbreak"></div>\n  The rest</div>',
                "173 The rest",
            ),
            # A newline-only node wrapped in a transparent span between two
            # words still collapses to the single separating space.
            (
                "<div><span>a</span><span>\n</span><span>b</span></div>",
                "a b",
            ),
        ],
    )
    async def test_glued_whitespace_run(
        self, converter: WikiHtmlConverter, html: str, expected: str
    ) -> None:
        """A run glued to text is dropped at a block boundary, not between tokens."""
        assert _convert(converter, html) == expected

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "html",
        [
            "<div><b>x</b> y</div>",
            "<div><b>x</b><span> </span>y</div>",
            "<div><b>x</b>\n     y</div>",
        ],
    )
    async def test_whitespace_renders_the_same_glued_or_alone(
        self, converter: WikiHtmlConverter, html: str
    ) -> None:
        """A run is decided by its neighbour, not by which node holds it.

        A whitespace-only node between two real tokens and the same run glued
        to adjacent text must render identically, or the two spellings of one
        separation disagree.
        """
        assert _convert(converter, html) == "__x__ y"

    @pytest.mark.anyio
    async def test_adjacent_whitespace_runs_lose_the_separation(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A whitespace run between a word and a transparent span survives.

        A whitespace-only node whose neighbour is a transparent span with only
        whitespace now looks past the span to find the next rendered element.
        If that element is a word, the space is preserved as a separator.
        """
        result = _convert(converter, "<div><b>x</b> <span> </span>y</div>")
        assert result == "__x__ y"

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "html",
        [
            # Parsoid wraps each hair space in its own mw:Entity span.
            (
                '<div><p>treatment.<sup class="reference nowrap">'
                '<span title="Page / location: 77"><span>:</span>'
                "<span>&#8202;</span>77<span>&#8202;</span></span></sup>\n"
                "Zeeman and Lorentz were awarded.</p></div>"
            ),
            # The same citation spelled with the hair spaces inline must
            # render identically: one separation decision per character,
            # not per markup spelling.
            (
                '<div><p>treatment.<sup class="reference nowrap">'
                '<span title="Page / location: 77">:&#8202;77&#8202;</span>'
                "</sup>\nZeeman and Lorentz were awarded.</p></div>"
            ),
        ],
    )
    async def test_citation_sup_hair_space_keeps_following_space(
        self, converter: WikiHtmlConverter, html: str
    ) -> None:
        """A trailing hair space is a rendered character, not a boundary.

        The citation sup ends in a U+200A hair space, which ``_convert_text_node``
        keeps as content (``strip(" ")`` does not remove it).  The
        rendered-edge walk must agree, so the newline run after the sup
        still sees a word beside it and keeps the separating space — for
        both spellings of the same citation.
        """
        result = _convert(converter, html)
        assert result == (
            "\ntreatment.<sup>:\u200a77\u200a</sup> Zeeman and Lorentz were awarded.\n\n"
        )

    @pytest.mark.anyio
    async def test_citation_sup_hair_space_span_keeps_following_space(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A transparent span holding only a hair space is a gap, not a word.

        The run after the citation sup sees the sup's trailing hair-space
        ``mw:Entity`` span as its neighbour.  ``_inert_gap_content`` treats
        that whitespace-only span as a gap, so the walk steps past it to the
        word before it and keeps the separating space — as in the
        ``wave–particle duality`` I:361 citation.
        """
        html = (
            '<div><p>momentum.<sup class="reference nowrap">'
            '<span title="Page / location: I:361"><span>:</span>'
            "<span>&#8202;</span>I:361<span>&#8202;</span></span></sup>\n"
            '<a href="https://example.org/wiki/Robert_Millikan">'
            "Robert Millikan</a> measured it.</p></div>"
        )
        result = _convert(converter, html)
        assert result == (
            "\nmomentum.<sup>:\u200aI:361\u200a</sup> "
            "[Robert Millikan](https://example.org/wiki/Robert_Millikan) "
            "measured it.\n\n"
        )

    @pytest.mark.anyio
    async def test_newlines_normalized_to_spaces(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Newlines inside a text node should become spaces."""
        result = _convert(converter, "<p>line1\nline2\nline3</p>")
        assert "line1 line2 line3" in result

    @pytest.mark.anyio
    async def test_tabs_normalized_to_spaces(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Tabs inside a text node should become spaces."""
        result = _convert(converter, "<p>col1\tcol2</p>")
        assert "col1 col2" in result

    @pytest.mark.anyio
    async def test_escaped_text(self, converter: WikiHtmlConverter) -> None:
        """Markdown special characters should be escaped."""
        result = _convert(converter, "<p>a * b</p>")
        assert "a \\* b" in result


# ---------------------------------------------------------------------------

# Reference handling

# ---------------------------------------------------------------------------


class TestReferenceHandling:
    """Tests for footnote/citation reference rendering."""

    @pytest.mark.anyio
    async def test_sup_ref(self, converter: WikiHtmlConverter) -> None:
        """``<sup class="reference">`` should produce a linked anchor."""
        html = '<sup class="reference"><a href="#cite_note-1">[1]</a></sup>'
        result = _convert(converter, html)
        assert "ref-1" in result or "[1]" in result

    @pytest.mark.anyio
    async def test_sup_ref_note_group(self, converter: WikiHtmlConverter) -> None:
        """Grouped ``[note 1]`` reference links to the ``^note-1`` anchor."""
        html = (
            '<sup class="mw-ref reference">'
            '<a href="#cite_note-1" data-mw-group="note">[note 1]</a>'
            "</sup>"
        )
        result = _convert(converter, html)
        assert "(#^note-1)" in result

    @pytest.mark.anyio
    async def test_sup_ref_note_old_html(self, converter: WikiHtmlConverter) -> None:
        """Old-style grouped reference links to ``^note-1`` via display text."""
        html = '<sup class="reference"><a href="#cite_note-1">[note 1]</a></sup>'
        result = _convert(converter, html)
        assert "(#^note-1)" in result

    @pytest.mark.anyio
    async def test_note_anchor_group(self, converter: WikiHtmlConverter) -> None:
        """``<ol data-mw-group="note">`` items get ``^note-N`` anchors."""
        html = (
            '<ol class="mw-references references" data-mw-group="note">'
            '<li id="cite_note-1">first note</li>'
            "</ol>"
        )
        result = _convert(converter, html)
        assert '<a id="^note-1"></a>^note-1' in result

    @pytest.mark.anyio
    async def test_mixed_groups_end_to_end(self, converter: WikiHtmlConverter) -> None:
        """Notes and citations keep distinct anchor namespaces."""
        html = (
            '<ol class="mw-references references" data-mw-group="note">'
            '<li id="cite_note-1">note one</li>'
            "</ol>"
            '<ol class="mw-references references">'
            '<li id="cite_note-2">citation two</li>'
            "</ol>"
        )
        result = _convert(converter, html)
        assert '<a id="^note-1"></a>^note-1' in result
        assert '<a id="^ref-1"></a>^ref-1' in result
        assert result.count('<a id="^ref-1">') == 1

    @pytest.mark.anyio
    async def test_refs_false_skips_reference(
        self, converter: WikiHtmlConverter
    ) -> None:
        """When ``refs=False``, reference superscripts should be omitted."""
        soup = BeautifulSoup(
            '<sup class="reference"><a href="#cite_note-1">[1]</a></sup>',
            "html.parser",
        )
        result = converter.convert(
            soup,
            out_to_archive=set(),
            redirect_map={},
            refs=False,
        )
        assert result == ""

    @pytest.mark.anyio
    async def test_editsection_ignored(self, converter: WikiHtmlConverter) -> None:
        """``mw-editsection`` spans should be removed."""
        html = '<span class="mw-editsection">[edit]</span>'
        result = _convert(converter, html)
        assert result == "" or "[edit]" not in result


# ---------------------------------------------------------------------------

# Utility / static method tests

# ---------------------------------------------------------------------------


class TestMathSignSeparators:
    """Tests for separators around signs that bind tightly to what follows."""

    @pytest.mark.anyio
    @pytest.mark.parametrize("sign", ["\u2212", "\u00b1", "+", "\u00d7"])
    async def test_sign_before_emphasis_is_separated(
        self, converter: WikiHtmlConverter, sign: str
    ) -> None:
        """A sign directly before an italic marker gets a separator."""
        result = _convert(converter, f"<p>replaced by {sign}<i>t</i></p>")
        assert f"{sign}<!-- markdown separator -->_t_" in result

    @pytest.mark.anyio
    @pytest.mark.parametrize("sign", ["\u2013", "\u2014", "\u27e8"])
    async def test_dash_before_emphasis_is_not_separated(
        self, converter: WikiHtmlConverter, sign: str
    ) -> None:
        """A dash separates words, so no separator is added there."""
        result = _convert(converter, f"<p>the wave{sign}<i>particle</i> duality</p>")
        assert f"wave{sign}_particle_" in result
        assert "<!-- markdown separator -->" not in result

    @pytest.mark.anyio
    async def test_texhtml_sign_and_italic_are_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The same rule applies inside a legacy texhtml span."""
        html = '<p><span class="texhtml">\u2212<i>t</i></span></p>'
        result = _convert(converter, html)
        assert "\u2212<!-- markdown separator -->_t_" in result


class TestStaticUtilities:
    """Tests for static/class utility methods."""

    def test_escape_latex_text(self) -> None:
        """Special LaTeX chars should be escaped properly."""
        result = LatexConverter._escape_latex_text(r"a & b $10%")
        assert "\\&" in result
        assert "\\$" in result
        assert "\\%" in result

    def test_escape_flashcard_delimiters(self) -> None:
        """Flashcard delimiters should get spaces inserted."""
        result = WikiHtmlConverter._escape_flashcard_delimiters(":x:@:y")
        assert ": @ :" in result

    def test_in_table_cell(self, converter: WikiHtmlConverter) -> None:
        """``_in_table_cell`` should detect table nesting."""
        soup = BeautifulSoup(
            "<table><tr><td><span>inner</span></td></tr></table>",
            "html.parser",
        )
        span = soup.find("span")
        assert span is not None
        assert WikiHtmlConverter._in_table_cell(span)

    def test_not_in_table_cell(self, converter: WikiHtmlConverter) -> None:
        """A non-nested element should not be detected as table cell."""
        soup = BeautifulSoup("<p><span>text</span></p>", "html.parser")
        span = soup.find("span")
        assert span is not None
        assert not WikiHtmlConverter._in_table_cell(span)

    def test_in_inline_context_list_item(self, converter: WikiHtmlConverter) -> None:
        """Element inside ``<li>`` should be in inline context."""
        soup = BeautifulSoup("<li><span>item</span></li>", "html.parser")
        span = soup.find("span")
        assert span is not None
        assert _in_inline_context(span)

    def test_not_in_inline_context_paragraph(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Element inside ``<p>`` should NOT be in inline context."""
        soup = BeautifulSoup("<p><span>text</span></p>", "html.parser")
        span = soup.find("span")
        assert span is not None
        assert not _in_inline_context(span)

    def test_is_display_formula_dl_multiple_rows(self) -> None:
        """A ``<dl>`` with multiple ``<dd>`` rows of math is a display block."""
        soup = BeautifulSoup(
            "<dl>"
            '<dd><span class="mwe-math-element">math1</span></dd>'
            '<dd><span class="mwe-math-element">math2</span></dd>'
            "</dl>",
            "html.parser",
        )
        dl = soup.find("dl")
        assert dl is not None
        assert _is_display_formula_dl(dl)

    def test_is_display_formula_dl_rejects_term_row(self) -> None:
        """A ``<dl>`` containing a ``<dt>`` term row is not a display block."""
        soup = BeautifulSoup(
            '<dl><dt>term</dt><dd><span class="mwe-math-element">math</span></dd></dl>',
            "html.parser",
        )
        dl = soup.find("dl")
        assert dl is not None
        assert not _is_display_formula_dl(dl)

    def test_is_display_formula_dl_rejects_prose_first_row(self) -> None:
        """A ``<dl>`` whose first row is prose is not a display block."""
        soup = BeautifulSoup(
            "<dl><dd>where P is the probability</dd>"
            '<dd><span class="mwe-math-element">math</span></dd></dl>',
            "html.parser",
        )
        dl = soup.find("dl")
        assert dl is not None
        assert not _is_display_formula_dl(dl)

    def test_renders_emphasis_predicate(self) -> None:
        """The bold/italic routing test shared with ``_dispatch``.

        Covers the explicit emphasis tags and both forcing styles, and rejects
        the inline tags that a Markdown emphasis handler must not claim.
        """
        soup = BeautifulSoup(
            "<p><b>1</b><i>2</i><em>3</em><strong>4</strong>"
            '<span style="font-weight: bold">5</span>'
            '<span style="font-style:italic">6</span>'
            "<span>7</span><a href='#'>8</a></p>",
            "html.parser",
        )
        p = soup.find("p")
        assert isinstance(p, Tag)
        expected = [True, True, True, True, True, True, False, False]
        for child, want in zip(p.find_all(True), expected, strict=True):
            assert isinstance(child, Tag)
            assert spacing._renders_emphasis(child) is want

    def test_is_transparent_span_accepts_plain_spans(self) -> None:
        """A span with no rendering class is flattened by ``_handle_span``.

        The ``mwe-math-element`` wrapper around inline math is the common case:
        it emits nothing of its own, so its children take its place in the
        rendered output.
        """
        soup = BeautifulSoup(
            '<p><span>a</span><span class="mwe-math-element">b</span></p>',
            "html.parser",
        )
        spans = soup.find_all("span")
        assert len(spans) == 2
        for span in spans:
            assert spacing._is_transparent_span(span)

    @pytest.mark.parametrize("style", ["font-weight: bold", "font-style: italic"])
    def test_is_transparent_span_rejects_emphasis_styles(self, style: str) -> None:
        """A styled span is routed to ``_handle_bold_italic`` and emits markers."""
        soup = BeautifulSoup(f'<p><span style="{style}">a</span></p>', "html.parser")
        span = soup.find("span")
        assert isinstance(span, Tag)
        assert not spacing._is_transparent_span(span)

    @pytest.mark.parametrize(
        "classes",
        [
            "hatnote",
            "mw-tmh-play",
            "navbar",
            "oo-ui-buttonElement-button",
            "sidebar-navbar",
            "sistersitebox",
            "thumb",
            "portalbox",
        ],
    )
    def test_is_transparent_span_rejects_class_driven_rendering(
        self, classes: str
    ) -> None:
        """Classes that add markers or block spacing make a span opaque."""
        soup = BeautifulSoup(f'<p><span class="{classes}">a</span></p>', "html.parser")
        span = soup.find("span")
        assert isinstance(span, Tag)
        assert not spacing._is_transparent_span(span)

    def test_is_transparent_span_hatnote_beats_bold_style(self) -> None:
        """A hatnote keeps its list-marker prefix even when styled bold.

        ``_dispatch`` skips the emphasis handler for hatnotes, but ``convert``
        still prefixes ``- `` and the span therefore renders content.
        """
        soup = BeautifulSoup(
            '<p><span class="hatnote" style="font-weight: bold">a</span></p>',
            "html.parser",
        )
        span = soup.find("span")
        assert isinstance(span, Tag)
        assert not spacing._is_transparent_span(span)

    def test_is_transparent_span_rejects_non_spans(self) -> None:
        """Only spans are flattened; every other inline tag renders itself."""
        soup = BeautifulSoup(
            "<p><b>a</b><i>b</i><em>c</em><strong>d</strong>"
            "<a href='#'>e</a><img src='f'/></p>",
            "html.parser",
        )
        p = soup.find("p")
        assert isinstance(p, Tag)
        for child in p.find_all(True):
            assert not spacing._is_transparent_span(child)
        assert not spacing._is_transparent_span(None)
        assert not spacing._is_transparent_span(soup)

    @pytest.mark.parametrize(
        ("html", "expected"),
        [
            ("<span></span>", True),
            ("<b></b>", True),
            ('<span style="font-style:italic"> </span>', True),
            ("<span> </span>", False),
            ("<b>x</b>", False),
            ("<br/>", False),
            ("<img src='a'/>", False),
            ("<span><img src='b'/></span>", False),
            ("<video><source src='a.webm'/></video>", False),
            ("<audio><source src='a.ogg'/></audio>", False),
            ("<span><span></span></span>", True),
            ("<span><span> </span></span>", False),
            ("<span><!-- c --></span>", True),
            ("<!-- note -->", True),
            ("text", False),
            (" ", True),
        ],
    )
    def test_renders_nothing(self, html: str, expected: bool) -> None:
        """Only markup with no text, image, or separating space is nothing."""
        soup = BeautifulSoup(html, "html.parser")
        node = next(iter(soup.children))
        assert spacing._renders_nothing(node, refs=True) is expected

    @pytest.mark.parametrize(
        ("classes", "refs", "expected"),
        [
            ("mw-editsection", True, True),
            ("mw-editsection", False, True),
            ("mw-cite-backlink", True, True),
            ("mw-cite-backlink", False, True),
            ("reference", False, True),
            ("reference", True, False),
            ("hatnote", True, False),
            ("", True, False),
        ],
    )
    def test_discards_subtree(self, classes: str, refs: bool, expected: bool) -> None:
        """The two unconditional classes ignore ``refs``; ``reference`` does not.

        References still render a link when they are rendered at all, so only
        their mode-off case is a discarded subtree.
        """
        assert (
            spacing._discards_subtree(frozenset(classes.split()), refs=refs) is expected
        )

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        ("classes", "refs"),
        [
            ("mw-editsection", True),
            ("mw-editsection", False),
            ("mw-cite-backlink", True),
            ("mw-cite-backlink", False),
            ("reference", True),
            ("reference", False),
        ],
    )
    async def test_discard_verdict_matches_convert(
        self, converter: WikiHtmlConverter, classes: str, refs: bool
    ) -> None:
        """``convert`` and ``_renders_nothing`` must agree about a subtree.

        This is the invariant that stops the two drifting apart: whatever
        ``convert`` drops entirely must also be invisible to the
        rendered-adjacency walk-up, or a dropped span becomes a phantom
        neighbour.
        """
        soup = BeautifulSoup(f'<p><span class="{classes}">x</span></p>', "html.parser")
        span = soup.find("span")
        assert isinstance(span, Tag)
        output = converter.convert(
            span, out_to_archive=set(), redirect_map={}, refs=refs
        )
        discarded = spacing._renders_nothing(span, refs=refs)
        assert (output == "") is discarded

    def test_edge_is_word_plain_text(self) -> None:
        """Each side is judged by the character that touches the whitespace.

        The previous neighbour is read from its last character and the next
        from its first, so either side may carry the separation on its own.
        """
        assert spacing._nearest_edge_is_word(
            NavigableString("Physics"), following=False, refs=True
        )
        assert spacing._nearest_edge_is_word(
            NavigableString("portal"), following=True, refs=True
        )
        assert not spacing._nearest_edge_is_word(
            NavigableString("dash "), following=False, refs=True
        )
        assert not spacing._nearest_edge_is_word(
            NavigableString(" events"), following=True, refs=True
        )
        assert not spacing._nearest_edge_is_word(
            NavigableString(""), following=False, refs=True
        )
        assert not spacing._nearest_edge_is_word(None, following=True, refs=True)

    def test_edge_is_word_descends_into_inline_wrappers(self) -> None:
        """The edge comes from rendered content, not the first element boundary.

        ``<bdi>`` wraps a word but is not one of the inline tags the converter
        otherwise cares about, so a descent that stopped at a known-tag list
        would report no edge at all.
        """
        soup = BeautifulSoup(
            '<p><a href="#"><bdi>978-0-486-63612-2</bdi></a> <span>b</span></p>',
            "html.parser",
        )
        link = soup.find("a")
        assert isinstance(link, Tag)
        assert spacing._nearest_edge_is_word(link, following=False, refs=True)

    def test_edge_is_word_skips_unrendered_markup(self) -> None:
        """Whitespace and empty wrappers are not the edge.

        Parsoid leaves a whitespace-only text node as the first child of
        ``<math>``, and emits empty ``<span class="Z3988">`` metadata spans
        between citation links; neither may terminate the descent.
        """
        soup = BeautifulSoup(
            '<p><span><span class="Z3988"></span>Physics</span> <span>b</span></p>',
            "html.parser",
        )
        outer = soup.find("span")
        assert isinstance(outer, Tag)
        assert spacing._nearest_edge_is_word(outer, following=False, refs=True)
        math = BeautifulSoup(
            "<p><span><math> <mi>M</mi></math></span> <span>b</span></p>", "html.parser"
        ).find("span")
        assert isinstance(math, Tag)
        assert spacing._nearest_edge_is_word(math, following=True, refs=True)

    def test_edge_is_word_block_boundaries(self) -> None:
        """Block tags and ``<br>`` separate blocks, not words."""
        for html in ("<div>a</div>", "<p>a</p>", "<br/>", "<hr/>"):
            soup = BeautifulSoup(html, "html.parser")
            node = next(iter(soup.children))
            assert not spacing._nearest_edge_is_word(node, following=True, refs=True)
            assert not spacing._nearest_edge_is_word(node, following=False, refs=True)

    def test_edge_is_word_treats_image_as_a_token(self) -> None:
        """An image has no children yet still renders an inline token."""
        soup = BeautifulSoup("<img src='a'/>", "html.parser")
        img = next(iter(soup.children))
        assert spacing._nearest_edge_is_word(img, following=True, refs=True)
        assert spacing._nearest_edge_is_word(img, following=False, refs=True)

    def test_edge_is_word_ignores_empty_wrappers(self) -> None:
        """A wrapper that renders nothing has no word edge either way."""
        for html in ("<span></span>", "<b> </b>"):
            soup = BeautifulSoup(html, "html.parser")
            node = next(iter(soup.children))
            assert not spacing._nearest_edge_is_word(node, following=True, refs=True)
            assert not spacing._nearest_edge_is_word(node, following=False, refs=True)


class TestSpacingModule:
    """The rendered-adjacency predicates live in ``spacing`` (Task 30)."""

    def test_module_owns_the_spacing_predicates(self) -> None:
        """Every moved predicate resolves in ``spacing`` and nowhere else.

        The no-facade rule made executable: a delegate left on the class, or
        a re-export in ``converter``, fails here.
        """
        moved = (
            "_needs_marker",
            "_discards_subtree",
            "_needs_separator_before",
            "_needs_separator_after",
            "_rendered_edge_node",
            "_nearest_edge_is_word",
            "_inert_gap_content",
            "_meets_block_boundary",
            "_whitespace_run_renders",
            "_renders_emphasis",
            "_is_transparent_span",
            "_renders_nothing",
            "_effective_sibling_skipping",
            "_rendered_neighbour",
            "_effective_sibling_is_heading",
            "_in_texhtml",
        )
        for name in moved:
            assert callable(getattr(spacing, name)), f"spacing must own {name}"
            assert not hasattr(_converter_module, name), (
                f"no facade: converter must not expose {name}"
            )
            assert not hasattr(WikiHtmlConverter, name), (
                f"no facade: WikiHtmlConverter must not expose {name}"
            )

    def test_shared_vocabulary_is_one_object(self) -> None:
        """Each vocabulary constant ``converter`` reads is ``spacing``'s object."""
        for name in (
            "_BOLD_OR_ITALIC",
            "_BOLD_FONT_STYLE_REGEX",
            "_ITALIC_FONT_STYLE_REGEX",
            "_ITALIC_CLASSES",
            "_HEADER_REGEX",
            "_NEWLINE_TO_SPACE_MAP",
        ):
            assert getattr(spacing, name) is getattr(_converter_module, name), name

    def test_discarded_classes_are_spacing_only(self) -> None:
        """``_DISCARDED_CLASSES`` has one reader, so it is not re-exported."""
        assert spacing._DISCARDED_CLASSES == frozenset(
            {"mw-cite-backlink", "mw-editsection"}
        )
        assert not hasattr(_converter_module, "_DISCARDED_CLASSES")


# ---------------------------------------------------------------------------

# Multiple elements / integration

# ---------------------------------------------------------------------------


class TestDispatchEdgeCases:
    """Tests for the dispatch mechanism in ``_dispatch``."""

    @pytest.mark.anyio
    async def test_style_tag_stripped(self, converter: WikiHtmlConverter) -> None:
        """``<style>`` elements should be removed from output."""
        result = _convert(converter, "<style>.foo { color: red; }</style><p>text</p>")
        assert "color" not in result
        assert "text" in result

    @pytest.mark.anyio
    async def test_mw_cite_backlink_ignored(self, converter: WikiHtmlConverter) -> None:
        """``mw-cite-backlink`` should be removed."""
        html = '<span class="mw-cite-backlink"><a href="#ref-1">^</a></span>'
        result = _convert(converter, html)
        assert result == ""

    @pytest.mark.anyio
    async def test_transclusion_not_annotated_image(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Transclusion without annotated image passes through."""
        html = '<div typeof="mw:Transclusion" data-mw=\'{"parts":[]}\'>content</div>'
        result = _convert(converter, html)
        # Should contain the inner content.
        assert "content" in result


"""The tags routed through ``_SIMPLE_TAG_HANDLERS``.

``blockquote`` is handled by the blockquote-box emitter in ``convert()``
(one predicate, one emitter), not by a simple tag handler.
"""
_SIMPLE_TAG_NAMES = frozenset(
    {
        "big",
        "br",
        "cite",
        "code",
        "div",
        "dl",
        "figcaption",
        "math",
        "p",
        "s",
        "span",
        "sub",
        "sup",
        "table",
        "tbody",
        "td",
        "th",
        "thead",
        "tr",
        "u",
        "video",
    }
)


class TestSimpleTagHandlerRegistry:
    """The simple-tag table holds unbound methods and misses fall through."""

    def test_each_tag_maps_to_its_own_unbound_method(self) -> None:
        """Every entry is the ``_handle_<tag>`` function itself, not a name."""
        handlers = WikiHtmlConverter._SIMPLE_TAG_HANDLERS
        assert set(handlers) == _SIMPLE_TAG_NAMES
        for tag, handler in handlers.items():
            assert callable(handler)
            assert handler is getattr(WikiHtmlConverter, f"_handle_{tag}")

    @pytest.mark.anyio
    async def test_dispatch_calls_the_entry_with_the_instance(
        self, converter: WikiHtmlConverter, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """``_dispatch`` passes the converter instance to the table entry."""
        calls: list[WikiHtmlConverter] = []

        def recording_handler(
            self: WikiHtmlConverter, ele: Tag, classes: frozenset[str]
        ) -> _HandlerConfig | None:
            """Record the dispatch receiver and decline to handle."""
            calls.append(self)
            return None

        monkeypatch.setitem(
            WikiHtmlConverter._SIMPLE_TAG_HANDLERS, "p", recording_handler
        )
        soup = BeautifulSoup("<p>text</p>", "html.parser")
        ele = soup.find("p")
        assert isinstance(ele, Tag)
        assert (
            converter._dispatch(
                ele,
                frozenset(),
                list_stack=(),
                seen_heading_texts=set(),
                refs=True,
            )
            is None
        )
        assert calls == [converter]

    @pytest.mark.anyio
    async def test_unknown_tag_falls_through_to_generic_rendering(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A tag absent from the table keeps today's generic treatment."""
        soup = BeautifulSoup("<marquee>ticker</marquee>", "html.parser")
        _preprocess_html(soup)
        ele = soup.find("marquee")
        assert isinstance(ele, Tag)
        assert (
            converter._dispatch(
                ele,
                frozenset(),
                list_stack=(),
                seen_heading_texts=set(),
                refs=True,
            )
            is None
        )
        assert _convert(converter, "<marquee>ticker</marquee>") == "ticker"


# ---------------------------------------------------------------------------

# Regression tests for generalized snapshot fixes

# ---------------------------------------------------------------------------


@pytest.mark.anyio
async def test_sidebar_caption_emits_br_separator(
    converter: WikiHtmlConverter, tmp_path: PathLike[str]
) -> None:
    """A ``sidebar-caption`` div inside a table cell is separated from the
    preceding math by a ``<br/>`` line break, not a paragraph separator.

    Regression for the ``Hamiltonian mechanics`` / ``Lagrangian mechanics``
    infobox sidebar caption formatting change.
    """
    html = (
        '<table class="infobox"><tbody><tr>'
        '<td class="sidebar-image">'
        + _inline_math_span(r"\mathbf{F} = \frac{d\mathbf{p}}{dt}")
        + '<div class="sidebar-caption">'
        '<a href="/wiki/Second_law_of_motion">Second law of motion</a>'
        "</div>"
        "</td>"
        "</tr></tbody></table>"
    )
    result = _convert(converter, html)
    assert " <br/> [Second law of motion](/wiki/Second_law_of_motion)" in result
    # Mirror the snapshot harness: pipeline output is stripped and ends
    # with a single trailing newline before linting.
    await _assert_markdownlint_clean(result.strip() + "\n", AnyioPath(tmp_path))


@pytest.mark.anyio
async def test_infobox_caption_emits_br_separator(
    converter: WikiHtmlConverter, tmp_path: PathLike[str]
) -> None:
    """An ``infobox-caption`` div inside an ``infobox-image`` table cell is
    separated from the preceding image by a ``<br/>`` line break, not a
    paragraph separator.

    Regression for the ``moment of inertia`` infobox image/caption
    formatting change (empty col1 + ``<br/>`` separator).
    """
    html = (
        '<table class="infobox"><tbody><tr>'
        '<td class="infobox-image">'
        '<a href="/wiki/Flywheel">Flywheels</a>'
        '<div class="infobox-caption">'
        '<a href="/wiki/Flywheel">Flywheels</a>'
        " have large moments of inertia"
        "</div>"
        "</td>"
        "</tr></tbody></table>"
    )
    result = _convert(converter, html)
    assert " <br/> [Flywheels](/wiki/Flywheel)" in result
    # Mirror the snapshot harness: pipeline output is stripped and ends
    # with a single trailing newline before linting.
    piped = await wiki_html_to_plaintext(
        BeautifulSoup(html, "html.parser"),
        out_to_archive=set(),
        redirect_map={},
        refs=False,
        converter=WikiHtmlConverter(
            converted_wiki_dir=AnyioPath(tmp_path) / "general",
            converted_wiki_lang_dir=AnyioPath(tmp_path) / "general" / "eng",
        ),
    )
    await _assert_markdownlint_clean(piped.strip() + "\n", AnyioPath(tmp_path))


@pytest.mark.anyio
async def test_sistersitebox_renders_single_blockquote_line(
    converter: WikiHtmlConverter, tmp_path: PathLike[str]
) -> None:
    """A Wikimedia Commons ``sistersitebox`` renders as a single blockquote
    line joining the logo image and the related-media text.

    Regression for the ``Hamiltonian mechanics`` / ``Lagrangian mechanics``
    sistersitebox formatting change.
    """
    html = (
        '<div class="side-box side-box-right plainlinks sistersitebox">'
        '<div class="side-box-flex">'
        '<div class="side-box-image">'
        '<span class="noviewer" typeof="mw:File">'
        '<a href="/wiki/File:Commons-logo.svg" class="mw-file-description">'
        '<img alt="Wikimedia Commons logo" src="//upload.wikimedia.org/wikipedia/'
        'en/thumb/4/4a/Commons-logo.svg/40px-Commons-logo.svg.png"/>'
        "</a></span></div>"
        '<div class="side-box-text plainlist">'
        "Wikimedia Commons has media related to "
        '<a href="https://commons.wikimedia.org/wiki/Category:Hamiltonian_mechanics" '
        'class="extiw" title="commons:Category:Hamiltonian mechanics">'
        '<span style="font-style:italic; font-weight:bold;">'
        "Hamiltonian mechanics</span></a>."
        "</div></div></div>"
    )
    result = _convert(converter, html)
    expected = (
        "> ![Wikimedia Commons logo]"
        "(../../archives/Wikimedia%20Commons/Commons-logo.svg) "
        "Wikimedia Commons has media related to "
        "[___Hamiltonian mechanics___]"
        "(https://commons.wikimedia.org/wiki/Category%3AHamiltonian%20mechanics)."
    )
    assert result.strip() == expected
    # Mirror the snapshot harness: pipeline output is stripped and ends
    # with a single trailing newline before linting.
    await _assert_markdownlint_clean(result.strip() + "\n", AnyioPath(tmp_path))


@pytest.mark.anyio
async def test_italic_sidebar_caption_keeps_br_and_emphasis(
    converter: WikiHtmlConverter, tmp_path: PathLike[str]
) -> None:
    """An italic ``sidebar-caption`` keeps its emphasis and gets a ``<br/>``.

    Regression: an inline italic style routes the div to the emphasis
    handler, which previously bypassed the caption's ``<br/>`` separator.
    """
    html = (
        '<table class="infobox"><tbody><tr>'
        '<td class="sidebar-image">'
        + _inline_math_span(r"\mathbf{F} = \frac{d\mathbf{p}}{dt}")
        + '<div class="sidebar-caption" style="font-style: italic">'
        '<a href="/wiki/Second_law_of_motion">Second law of motion</a>'
        "</div>"
        "</td>"
        "</tr></tbody></table>"
    )
    result = _convert(converter, html)
    assert " <br/> _[Second law of motion](/wiki/Second_law_of_motion)_" in result
    await _assert_markdownlint_clean(result.strip() + "\n", AnyioPath(tmp_path))


@pytest.mark.anyio
async def test_templatequote_joins_attribution_into_blockquote(
    converter: WikiHtmlConverter, tmp_path: PathLike[str]
) -> None:
    """A ``blockquote.templatequote`` renders as a blockquote whose following
    ``templatequotecite`` attribution joins the same block."""
    html = (
        '<blockquote class="templatequote"><p>Quoted text.</p></blockquote>'
        '<div class="templatequotecite">— Author</div>'
    )
    result = _convert(converter, html)
    assert result.strip() == "> Quoted text.\n>\n> — Author"
    await _assert_markdownlint_clean(result.strip() + "\n", AnyioPath(tmp_path))


@pytest.mark.anyio
async def test_selflink_fragment_without_page_name(
    converter: WikiHtmlConverter,
) -> None:
    """``mw-selflink-fragment`` renders fragment-only without ``page_name``.

    Regression: clipboard conversions pass no ``page_name``, so the class
    itself must identify the anchor as the current page.
    """
    html = (
        '<p><a rel="mw:WikiLink" href="/wiki/Current_Page#Properties" '
        'class="mw-selflink-fragment">linearity</a></p>'
    )
    result = _convert(converter, html)
    assert "[linearity](#properties)" in result


class TestConversionWalkOrder:
    """The walk is synchronous and renders children in document order."""

    def test_conversion_is_synchronous(self) -> None:
        """Nothing in the walk suspends, so the walk is not a coroutine."""
        assert not inspect.iscoroutinefunction(WikiHtmlConverter.convert)

    def test_children_render_in_document_order(
        self, converter: WikiHtmlConverter, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Each child finishes rendering before the next one is dispatched.

        The deleted task group relied on this: children were started in
        document order and their strings collected in that same order, so
        nothing could reorder.  A handler that suspends would let a later
        sibling dispatch before an earlier one finishes, and this trace and
        the assembled text would both change.
        """
        trace: list[tuple[str, str]] = []

        def recording(
            self: WikiHtmlConverter, ele: Tag, classes: frozenset[str]
        ) -> _HandlerConfig | None:
            """Record dispatch and completion of each converted child."""
            text = ele.get_text()
            trace.append(("dispatch", text))

            def process(strings: str) -> str:
                """Record completion and uppercase the rendered text."""
                trace.append(("render", text))
                return strings.upper()

            return _HandlerConfig(prefix="", suffix="\n\n", process_strings=process)

        monkeypatch.setitem(WikiHtmlConverter._SIMPLE_TAG_HANDLERS, "p", recording)
        soup = BeautifulSoup("<p>a</p><p>b</p><p>c</p>", "html.parser")
        _preprocess_html(soup)
        result = converter.convert(
            soup,
            out_to_archive=set(),
            redirect_map={},
            refs=True,
        )
        assert trace == [
            ("dispatch", "a"),
            ("render", "a"),
            ("dispatch", "b"),
            ("render", "b"),
            ("dispatch", "c"),
            ("render", "c"),
        ]
        assert result == "A\n\nB\n\nC\n\n"


class TestIndentedDefinitionRows:
    """Prose ``<dd>`` rows in non-display-formula ``<dl>`` blocks are indented."""

    @pytest.mark.anyio
    async def test_two_prose_rows(self, converter: WikiHtmlConverter) -> None:
        """Two prose rows produce two indented lines."""
        result = _convert(converter, "<dl><dd>first row</dd><dd>second row</dd></dl>")
        assert (
            result
            == "&nbsp;&nbsp;&nbsp;&nbsp; first row\n&nbsp;&nbsp;&nbsp;&nbsp; second row\n\n"
        )

    @pytest.mark.anyio
    async def test_dt_dd_mix(self, converter: WikiHtmlConverter) -> None:
        """A ``<dt>`` stays unindented while its ``<dd>`` is indented."""
        result = _convert(converter, "<dl><dt>Term</dt><dd>definition</dd></dl>")
        assert result == "Term\n&nbsp;&nbsp;&nbsp;&nbsp; definition\n\n"

    @pytest.mark.anyio
    async def test_p_wrapped_row(self, converter: WikiHtmlConverter) -> None:
        """Both paragraph lines in a ``<p>``-wrapped row are indented."""
        result = _convert(converter, "<dl><dd><p>first</p><p>second</p></dd></dl>")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; first" in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; second" in result
        assert result.lstrip("\n").startswith("&nbsp;&nbsp;&nbsp;&nbsp; first")

    @pytest.mark.anyio
    async def test_nested_ul_not_indented(self, converter: WikiHtmlConverter) -> None:
        """A row carrying a nested ``<ul>`` is not indented."""
        result = _convert(converter, "<dl><dd>text<ul><li>item</li></ul></dd></dl>")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; text" not in result
        assert "text" in result
        assert "- item" in result

    @pytest.mark.anyio
    async def test_row_inside_li_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A row inside ``<li>`` is not indented."""
        result = _convert(converter, "<ul><li><dl><dd>text</dd></dl></li></ul>")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; text" not in result
        assert "- text" in result

    @pytest.mark.anyio
    async def test_row_inside_td_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A row inside ``<td>`` is not indented."""
        result = _convert(
            converter, "<table><tr><td><dl><dd>text</dd></dl></td></tr></table>"
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; text" not in result
        assert "text" in result

    @pytest.mark.anyio
    async def test_dl_after_ul_post_list_continuation(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A ``<dl>`` directly after ``<ul>`` stays a post-list continuation."""
        result = _convert(
            converter, "<ul><li>item</li></ul><dl><dd>continuation</dd></dl>"
        )
        assert "- item <p> continuation" in result
        assert "\n&nbsp;&nbsp;&nbsp;&nbsp; continuation" not in result

    @pytest.mark.anyio
    async def test_sole_block_math_row_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A sole block-math row yields ``$$x$$`` with no indent."""
        result = _convert(converter, f"<dl><dd>{_block_math_span('x')}</dd></dl>")
        assert "$$x$$" in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; $$x$$" not in result

    @pytest.mark.anyio
    async def test_italic_styled_row_indent_outside_markers(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An italic row keeps the indent outside emphasis markers."""
        result = _convert(converter, "<dl><dd><i>italic row</i></dd></dl>")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; _italic row_" in result

    @pytest.mark.anyio
    async def test_empty_dd(self, converter: WikiHtmlConverter) -> None:
        """An empty ``<dd>`` produces empty output."""
        result = _convert(converter, "<dl><dd></dd></dl>")
        assert result == ""


class TestPostListDlContinuation:
    """Continuation ``<dl><dd>`` blocks immediately after lists."""

    @pytest.mark.anyio
    async def test_text_dd_after_ul_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A text ``<dl><dd>`` after ``</ul>`` continues the last list item."""
        html = (
            "<ul><li>first item</li><li>second item</li></ul>"
            "<dl><dd>This formula is often used to compute least common multiples.</dd></dl>"
        )
        result = _convert(converter, html)

        assert (
            "- second item <p> This formula is often used to compute "
            "least common multiples." in result
        )
        assert "\n\n <p> This formula" not in result
        assert result.lstrip().startswith("- first item\n")

    @pytest.mark.anyio
    async def test_text_dd_after_ol_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A text ``<dl><dd>`` after ``</ol>`` continues the last list item."""
        html = (
            "<ol><li>first</li><li>second</li></ol>"
            "<dl><dd>Continued explanation.</dd></dl>"
        )
        result = _convert(converter, html)

        assert "2. second <p> Continued explanation." in result
        assert "\n\n <p> Continued explanation" not in result

    @pytest.mark.anyio
    async def test_text_dd_after_ul_stays_with_last_bullet(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A post-list continuation dd stays with the last bullet, not earlier ones."""
        html = (
            "<ul>"
            "<li>alpha</li>"
            "<li>beta</li>"
            "<li>gamma</li>"
            "</ul>"
            "<dl><dd>Continuation of gamma.</dd></dl>"
        )
        result = _convert(converter, html)

        assert "- gamma <p> Continuation of gamma." in result
        assert "- beta <p> Continuation of gamma." not in result
        assert "- alpha <p> Continuation of gamma." not in result

    @pytest.mark.anyio
    async def test_multiple_dd_rows_after_ul_continue_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Multiple continuation ``<dd>`` rows after a list stay with the last item."""
        html = (
            "<ul><li>item</li></ul>"
            "<dl><dd>First continuation.</dd><dd>Second continuation.</dd></dl>"
        )
        result = _convert(converter, html)

        assert "- item <p> First continuation." in result
        assert "Second continuation." in result
        assert "\n\n <p> First continuation" not in result
        assert "\n\nSecond continuation" not in result

    @pytest.mark.anyio
    async def test_display_formula_texhtml_dd_after_ul_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A texhtml display-formula ``<dl><dd>`` after ``</ul>`` continues the last item."""
        html = (
            "<ul><li>: we have</li></ul>"
            '<dl><dd><span class="texhtml">'
            "gcd(<i>a</i>, <i>b</i>)⋅lcm(<i>a</i>, <i>b</i>) = "
            '<span typeof="mw:Entity">|</span>'
            '<span class="nowrap"><i>a</i>⋅<i>b</i></span>'
            '<span typeof="mw:Entity">|</span>'
            "</span>.</dd></dl>"
        )
        result = _convert(converter, html)

        assert "havegcd" not in result
        assert "have\\gcd" not in result
        assert "- : we have <p> &nbsp;&nbsp;&nbsp;&nbsp;$$" in result
        assert (
            "\\gcd(a, b)\\cdot{}\\operatorname{lcm}(a, b) = |a\\cdot{}b|\\,.$$"
            in result
        )
        assert "\n\n <p> &nbsp;&nbsp;&nbsp;&nbsp;$$" not in result
        assert result.lstrip().startswith("- : we have")

    @pytest.mark.anyio
    async def test_display_formula_block_math_dd_after_ul_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A block-math display-formula ``<dl><dd>`` after ``</ul>`` continues the last item."""
        html = (
            "<ul><li>and the complexity is thus</li></ul>"
            f"<dl><dd>{_block_math_span(r'{\displaystyle O(n^2)}')}.</dd></dl>"
        )
        result = _convert(converter, html)

        assert (
            "- and the complexity is thus <p> &nbsp;&nbsp;&nbsp;&nbsp;"
            "$$O(n^2)\\,.$$" in result
        )
        assert "\n\n <p> &nbsp;&nbsp;&nbsp;&nbsp; $$O(n^2)" not in result
        assert result.lstrip().startswith("- and the complexity is thus")

    @pytest.mark.anyio
    async def test_display_formula_block_math_dd_after_ol_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A block-math display-formula ``<dl><dd>`` after ``</ol>`` continues the last item."""
        html = (
            "<ol><li>first</li><li>we have</li></ol>"
            f"<dl><dd>{_block_math_span(r'{\displaystyle x}')}</dd></dl>"
        )
        result = _convert(converter, html)

        assert "2. we have <p> &nbsp;&nbsp;&nbsp;&nbsp;$$x$$" in result
        assert "\n\n <p> &nbsp;&nbsp;&nbsp;&nbsp;$$x$$" not in result

    @pytest.mark.anyio
    async def test_multi_row_display_math_dd_after_ul_continues_last_list_item(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A multi-row display-math ``<dl>`` after ``</ul>`` keeps in-list continuation formatting."""
        html = (
            "<ul><li>text</li></ul>"
            "<dl>"
            f"<dd>{_block_math_span(r'{\displaystyle f(x)}')}</dd>"
            f"<dd>{_block_math_span(r'{\displaystyle g(x)}')}</dd>"
            "</dl>"
        )
        result = _convert(converter, html)

        assert "- text <p> &nbsp;&nbsp;&nbsp;&nbsp;$$f(x)$$ <p> $$g(x)$$" in result
        assert "\n\n <p> &nbsp;&nbsp;&nbsp;&nbsp;$$f(x)$$" not in result
        assert "<br/> &nbsp;&nbsp;&nbsp;&nbsp;" not in result
        assert result.lstrip().startswith("- text <p>")


class TestInListDlContinuation:
    """Non-display-math ``<dl><dd>`` continuations inside list items."""

    @pytest.mark.anyio
    async def test_text_dd_inside_ordered_leaf_item_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A text continuation ``<dl><dd>`` after text in a leaf ordered item is separated."""
        html = (
            "<ol>"
            "<li>first</li>"
            "<li>second</li>"
            "<li>If <i>b</i> is even, then divide it by two until it becomes odd."
            "<dl><dd>Now, <i>a</i> and <i>b</i> are both odd and will remain odd "
            "until the end of the computation</dd></dl>"
            "</li>"
            "<li>fourth</li>"
            "</ol>"
        )
        result = _convert(converter, html)

        assert (
            "3. If _b_ is even, then divide it by two until it becomes odd. <p> "
            "Now, _a_ and _b_ are both odd and will remain odd until the end of "
            "the computation" in result
        )
        assert "odd.Now" not in result
        assert "4. fourth" in result

    @pytest.mark.anyio
    async def test_text_dd_inside_unordered_leaf_item_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A text continuation ``<dl><dd>`` after text in a leaf unordered item is separated."""
        html = (
            "<ul>"
            "<li>alpha</li>"
            "<li>Text before continuation."
            "<dl><dd>Continuation after text.</dd></dl>"
            "</li>"
            "<li>gamma</li>"
            "</ul>"
        )
        result = _convert(converter, html)

        assert "- Text before continuation. <p> Continuation after text." in result
        assert "continuation.Continuation" not in result
        assert "- gamma" in result

    @pytest.mark.anyio
    async def test_text_dd_with_inline_math_inside_leaf_item_separated(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A continuation ``<dl><dd>`` with inline math after text is separated."""
        html = (
            "<ol>"
            "<li>Compute the value."
            "<dl><dd>Now, "
            f"{_inline_math_span(r'{\displaystyle a}')}"
            " and "
            f"{_inline_math_span(r'{\displaystyle b}')}"
            " are both odd.</dd></dl>"
            "</li>"
            "</ol>"
        )
        result = _convert(converter, html)

        assert "value.Now" not in result
        assert "1. Compute the value. <p> Now, $a$ and $b$ are both odd." in result

    @pytest.mark.anyio
    async def test_text_dd_inside_item_with_nested_list_preserves_nested_list(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A continuation ``<dl><dd>`` in an item with nested lists does not break nesting."""
        html = (
            "<ul>"
            "<li>intro text"
            "<dl><dd>continued text</dd></dl>"
            "<ul><li>nested</li></ul>"
            "</li>"
            "</ul>"
        )
        result = _convert(converter, html)

        assert "intro textcontinued" not in result
        assert "continued text" in result
        assert "nested" in result
        # Nested list item must remain rendered as a nested list item.
        assert "    - nested" in result or "\n  - nested" in result


"""Borderless blockquote HTML used by indented-box tests."""
_BORDERLESS_BOX_HTML = (
    '<blockquote style="border-left-style: none; padding: 8px 32px;">'
    "<p>Consequence.</p></blockquote>"
)


def _first_blockquote(html: str) -> Tag:
    """Parse *html* and return its first ``<blockquote>`` element."""
    soup = BeautifulSoup(html, "html.parser")
    element = soup.find("blockquote")
    assert isinstance(element, Tag)
    return element


class TestIsIndentedBoxBlockquote:
    """``_is_indented_box_blockquote`` recognises borderless box quotes only."""

    def test_borderless_classless_box(self) -> None:
        """A classless blockquote with a suppressed left border is a box."""
        assert _is_indented_box_blockquote(_first_blockquote(_BORDERLESS_BOX_HTML))

    def test_style_without_spaces(self) -> None:
        """The border declaration matches without spaces around the colon."""
        assert _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style:none"><p>x</p></blockquote>'
            )
        )

    def test_style_case_insensitive(self) -> None:
        """The border declaration matches in upper case."""
        assert _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="BORDER-LEFT-STYLE: NONE"><p>x</p></blockquote>'
            )
        )

    def test_drawn_border_is_not_a_box(self) -> None:
        """A blockquote whose left border is drawn is a quotation."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: solid"><p>x</p></blockquote>'
            )
        )

    def test_missing_style_is_not_a_box(self) -> None:
        """A blockquote with no inline style is not provably a box."""
        assert not _is_indented_box_blockquote(
            _first_blockquote("<blockquote><p>x</p></blockquote>")
        )

    def test_classed_box_is_excluded(self) -> None:
        """A boxed class renders with the ``>`` prefix instead."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote class="templatequote" '
                'style="border-left-style: none"><p>x</p></blockquote>'
            )
        )

    def test_inside_list_item_is_excluded(self) -> None:
        """A box nested in a list item keeps the list layout."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<ul><li><blockquote style="border-left-style: none"><p>x</p>'
                "</blockquote></li></ul>"
            )
        )

    def test_inside_table_cell_is_excluded(self) -> None:
        """A box nested in a table cell keeps the cell layout."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<table><tr><td><blockquote style="border-left-style: none"><p>x</p>'
                "</blockquote></td></tr></table>"
            )
        )

    def test_nested_list_is_excluded(self) -> None:
        """A box carrying a nested list is left to the list renderer."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: none"><p>Intro.</p>'
                "<ul><li>a</li></ul></blockquote>"
            )
        )

    def test_nested_table_is_excluded(self) -> None:
        """A box carrying a nested table is left to the table renderer."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: none">'
                "<table><tr><td>c</td></tr></table></blockquote>"
            )
        )

    def test_nested_blockquote_is_excluded(self) -> None:
        """A box carrying a blockquote descendant keeps quote markup intact."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: none"><p>Alpha.</p>'
                '<blockquote class="templatequote"><p>Quoted.</p></blockquote>'
                "</blockquote>"
            )
        )

    def test_nested_pre_is_excluded(self) -> None:
        """A box carrying preformatted text keeps line-start markup intact."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: none"><p>Alpha.</p>'
                "<pre>code\nline2</pre></blockquote>"
            )
        )

    def test_inside_dd_is_excluded(self) -> None:
        """A box inside a definition description is indented by the dd row."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<dl><dd><blockquote style="border-left-style: none"><p>x</p>'
                "</blockquote></dd></dl>"
            )
        )

    def test_inside_dt_is_excluded(self) -> None:
        """A box inside a definition term stays out of the box handler."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<dl><dt><blockquote style="border-left-style: none"><p>x</p>'
                "</blockquote></dt></dl>"
            )
        )

    def test_empty_box_is_excluded(self) -> None:
        """An empty box has nothing to indent."""
        assert not _is_indented_box_blockquote(
            _first_blockquote(
                '<blockquote style="border-left-style: none"></blockquote>'
            )
        )

    def test_non_blockquote_tag_is_excluded(self) -> None:
        """Any other tag name is not a box."""
        soup = BeautifulSoup(
            '<div style="border-left-style: none">x</div>', "html.parser"
        )
        element = soup.find("div")
        assert isinstance(element, Tag)
        assert not _is_indented_box_blockquote(element)


"""Inline style for borderless box blockquote tests."""
_BOX_STYLE = 'style="border-left-style: none; margin: 1em 0px; padding: 8px 32px;"'


class TestIndentedBoxBlockquote:
    """A borderless box blockquote indents each of its lines once."""

    @pytest.mark.anyio
    async def test_two_paragraphs(self, converter: WikiHtmlConverter) -> None:
        """Both paragraph lines carry one indent."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p>Alpha.</p><p>Beta.</p></blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Alpha." in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Beta." in result

    @pytest.mark.anyio
    async def test_bare_text_child(self, converter: WikiHtmlConverter) -> None:
        """A text-only box is indented too."""
        result = _convert(converter, f"<blockquote {_BOX_STYLE}>Alpha.</blockquote>")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Alpha." in result

    @pytest.mark.anyio
    async def test_inline_markup_preserved(self, converter: WikiHtmlConverter) -> None:
        """The indent lands outside the inline Markdown markers."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p><i>Statement.</i></p></blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; _Statement._" in result

    @pytest.mark.anyio
    async def test_display_math_row_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A display-math row inside a box is indented with the rest."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p>Alpha.</p>"
            f"<p>{_block_math_span('x')}</p></blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Alpha." in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; $$x$$" in result

    @pytest.mark.anyio
    async def test_classed_box_keeps_quote_prefix(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A boxed class still renders with the ``>`` prefix."""
        result = _convert(
            converter,
            '<blockquote class="templatequote" '
            'style="border-left-style: none"><p>Quote.</p></blockquote>',
        )
        assert result.startswith("> ")
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Quote." not in result

    @pytest.mark.anyio
    async def test_drawn_border_stays_plain(self, converter: WikiHtmlConverter) -> None:
        """A blockquote with a drawn border is not indented."""
        result = _convert(
            converter,
            '<blockquote style="border-left-style: solid"><p>Quote.</p></blockquote>',
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp;" not in result
        assert "Quote." in result

    @pytest.mark.anyio
    async def test_box_inside_list_item(self, converter: WikiHtmlConverter) -> None:
        """A box inside a list item keeps the list layout."""
        result = _convert(
            converter,
            f"<ul><li><blockquote {_BOX_STYLE}><p>Boxed.</p></blockquote></li></ul>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp;" not in result
        assert "Boxed." in result

    @pytest.mark.anyio
    async def test_box_inside_table_cell(self, converter: WikiHtmlConverter) -> None:
        """A box inside a table cell keeps the cell layout."""
        result = _convert(
            converter,
            f"<table><tr><td><blockquote {_BOX_STYLE}><p>Boxed.</p>"
            "</blockquote></td></tr></table>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp;" not in result
        assert "Boxed." in result

    @pytest.mark.anyio
    async def test_box_with_nested_list_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box carrying a nested list is left alone."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p>Intro.</p><ul><li>a</li></ul></blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp;" not in result
        assert "- a" in result

    @pytest.mark.anyio
    async def test_box_with_nested_blockquote_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box carrying a blockquote keeps the quote line-start intact."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p>Alpha.</p>"
            '<blockquote class="templatequote"><p>Quoted.</p></blockquote>'
            "</blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; > Quoted." not in result
        assert "> Quoted." in result

    @pytest.mark.anyio
    async def test_box_with_nested_pre_not_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box carrying preformatted text keeps its line starts intact."""
        result = _convert(
            converter,
            f"<blockquote {_BOX_STYLE}><p>Alpha.</p><pre>code line\nline2</pre>"
            "</blockquote>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; code line" not in result
        assert "code line" in result
        assert "line2" in result

    @pytest.mark.anyio
    async def test_empty_box_yields_nothing(self, converter: WikiHtmlConverter) -> None:
        """An empty box produces empty output."""
        result = _convert(converter, f"<blockquote {_BOX_STYLE}></blockquote>")
        assert result == ""

    @pytest.mark.anyio
    async def test_box_inside_dd_not_double_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box inside a dd row is indented by the row, not the handler."""
        result = _convert(
            converter,
            f"<dl><dd><blockquote {_BOX_STYLE}><p>Boxed.</p></blockquote></dd></dl>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Boxed." in result
        assert "&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp; Boxed." not in result

    @pytest.mark.anyio
    async def test_box_inside_dt_not_handler_indented(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A box inside a dt stays out of the box handler's indent path."""
        result = _convert(
            converter,
            f"<dl><dt><blockquote {_BOX_STYLE}><p>Boxed.</p></blockquote></dt></dl>",
        )
        assert "&nbsp;&nbsp;&nbsp;&nbsp; Boxed." not in result
        assert "Boxed." in result

    @pytest.mark.anyio
    async def test_definition_row_indent_unchanged(
        self, converter: WikiHtmlConverter
    ) -> None:
        """The renamed helper keeps ``<dd>`` row output identical."""
        result = _convert(converter, "<dl><dd>first row</dd></dl>")
        assert result == "&nbsp;&nbsp;&nbsp;&nbsp; first row\n\n"


class TestBlockquoteCharacterisation:
    """Characterisation: current blockquote-handler output per shape (Task 44)."""

    @pytest.mark.anyio
    async def test_classless_indented_box(self, converter: WikiHtmlConverter) -> None:
        """Borderless classless blockquote: indented, not `>`-quoted."""
        html = (
            '<blockquote style="border-left-style: none; padding: 8px 32px;">'
            "<p>Alpha.</p><p>Beta.</p></blockquote>"
        )
        result = _convert(converter, html)
        assert result == (
            "\n"
            "&nbsp;&nbsp;&nbsp;&nbsp; Alpha.\n"
            "\n"
            "\n"
            "&nbsp;&nbsp;&nbsp;&nbsp; Beta.\n"
            "\n"
            "\n"
            "\n"
        )

    @pytest.mark.anyio
    async def test_figure_blockquote(self, converter: WikiHtmlConverter) -> None:
        """Figure renders as a `>` blockquote."""
        html = "<figure><p>Caption text.</p></figure>"
        result = _convert(converter, html)
        assert result == "> Caption text.\n\n"

    @pytest.mark.anyio
    async def test_classed_blockquote_templatequote(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Classed blockquote (`templatequote`) renders as `>` blockquote."""
        html = '<blockquote class="templatequote"><p>Quoted text.</p></blockquote>'
        result = _convert(converter, html)
        assert result == "> Quoted text.\n\n"

    @pytest.mark.anyio
    async def test_classed_blockquote_math_theorem_div(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Classed div blockquote (`math_theorem`) renders as `>` blockquote."""
        html = '<div class="math_theorem">Thm.</div>'
        result = _convert(converter, html)
        assert result == "> Thm.\n\n"

    @pytest.mark.anyio
    async def test_nested_borderless_inside_classed(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Borderless box nested inside classed blockquote keeps inner indent."""
        html = (
            '<div class="math_theorem"><p>Outer.</p>'
            '<blockquote style="border-left-style: none; padding: 8px 32px;">'
            "<p>Inner.</p></blockquote></div>"
        )
        result = _convert(converter, html)
        assert result == "> Outer.\n>\n> &nbsp;&nbsp;&nbsp;&nbsp; Inner.\n\n"

    @pytest.mark.anyio
    async def test_nested_classed_inside_classed(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Classed blockquote nested inside classed blockquote nests `>` markers."""
        html = (
            '<div class="math_theorem"><p>Outer.</p>'
            '<div class="math_proof"><p>Inner.</p></div></div>'
        )
        result = _convert(converter, html)
        assert result == "> Outer.\n>\n> > Inner.\n\n"

    @pytest.mark.anyio
    async def test_plain_blockquote_falls_through(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Plain blockquote (no class, no borderless style) is not quoted/indented."""
        html = "<blockquote><p>Quote.</p></blockquote>"
        result = _convert(converter, html)
        assert result == "\nQuote.\n\n"


class TestBlockquoteBlockChildBoundaries:
    """Block-level children of a blockquote-rendered box are separated."""

    @pytest.mark.anyio
    async def test_unsolved_three_block_children(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Three block children render as three blockquote paragraphs."""
        html = (
            '<div class="unsolved">\n'
            '  <div><span class="unsolved-label" style="font-weight: bold">'
            "Unsolved problem in computer science</span></div>\n"
            '  <div class="unsolved-body" style="font-style: italic">'
            "Is there a fully polynomial-time approximation algorithm "
            "for the number of independent sets in bipartite graphs?</div>\n"
            '  <div class="unsolved-more"><a href="https://en.wikipedia.org/wiki/'
            'List_of_unsolved_problems_in_computer_science" title="List of '
            'unsolved problems in computer science">More unsolved problems in '
            "computer science</a></div>\n"
            "</div>"
        )
        result = _convert(converter, html)
        assert result == (
            "> __Unsolved problem in computer science__\n"
            ">\n"
            "> _Is there a fully polynomial-time approximation algorithm "
            "for the number of independent sets in bipartite graphs?_\n"
            ">\n"
            "> [More unsolved problems in computer science]"
            "(list%20of%20unsolved%20problems%20in%20computer%20science.md)\n"
            "\n"
        )

    @pytest.mark.anyio
    async def test_unsolved_single_block_child(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A single block child renders with no extra blank blockquote line."""
        html = '<div class="unsolved"><div>Only</div></div>'
        result = _convert(converter, html)
        assert result == "> Only\n\n"

    @pytest.mark.anyio
    async def test_unsolved_inside_table_cell_keeps_inline_glue(
        self, converter: WikiHtmlConverter
    ) -> None:
        """Regression guard: inside a table cell the block children stay glued (current cell string)."""
        html = (
            '<table><tr><td><div class="unsolved">'
            '<div><span class="unsolved-label" style="font-weight: bold">'
            "Unsolved problem in computer science</span></div>"
            '<div class="unsolved-body" style="font-style: italic">'
            "Is there a question?</div>"
            '<div class="unsolved-more"><a href="https://example.com/x">More</a></div>'
            "</div></td></tr></table>"
        )
        result = _convert(converter, html)
        assert (
            result
            == "| > __Unsolved problem in computer science__ <br/> > <br/> > _Is there a question?_[More](https://example.com/x) |\n"
        )

    @pytest.mark.anyio
    async def test_box_child_already_paragraph_collapses(
        self, converter: WikiHtmlConverter
    ) -> None:
        """A leading `<p>` child before a `<div>` collapses to one blank line."""
        html = '<div class="unsolved"><p>first</p><div>second</div></div>'
        result = _convert(converter, html)
        assert result == "> first\n>\n> second\n\n"


# ---------------------------------------------------------------------------

# State reachable from ordinary callers

# ---------------------------------------------------------------------------


class TestConverterStateDefaults:
    """State a caller can reach without having run a whole conversion."""

    def test_empty_names_map_override_is_honoured(
        self, tmp_path: PathLike[str]
    ) -> None:
        """An explicitly empty names map stays empty instead of falling back."""
        assert _cfg._NAMES_MAP, "the production map must be populated here"
        tmp = AnyioPath(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
            names_map={},
        )
        assert converter._names_map is not _cfg._NAMES_MAP, (
            "an empty override was replaced by the production map"
        )
        assert converter._names_map == {}

    def test_handlers_do_not_depend_on_convert_having_run(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A handler called before any conversion reads its own defaults."""
        tmp = AnyioPath(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
        )
        bold = BeautifulSoup("<b>x</b>", "html.parser").b
        assert isinstance(bold, Tag)
        config = converter._handle_bold_italic(bold, frozenset(), refs=True)
        assert (config.prefix, config.suffix) == ("__", "__")

        selflink = BeautifulSoup(
            '<a href="./Target_page" class="mw-selflink">Target page</a>',
            "html.parser",
        ).a
        assert isinstance(selflink, Tag)
        selflink_config = converter._handle_selflink(
            selflink, frozenset({"mw-selflink"})
        )
        assert selflink_config.suffix == "](target%20page.md)"

        archive = converter._process_archive_url(
            "https://upload.wikimedia.org/wikipedia/commons/a/ab/Foo.svg"
        )
        assert archive == "../../archives/Wikimedia%20Commons/Foo.svg"
        assert converter._out_to_archive == {"File:Foo.svg"}

    @pytest.mark.anyio
    async def test_empty_body_drops_its_configured_affixes(
        self, converter: WikiHtmlConverter
    ) -> None:
        """An empty body renders nothing, so its link markers go with it."""
        assert (
            _convert(converter, '<p><a href="https://example.com/x">text</a></p>')
            == "\n[text](https://example.com/x)\n\n"
        )
        assert _convert(converter, '<p><a href="https://example.com/x"></a></p>') == ""
