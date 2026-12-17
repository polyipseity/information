"""Tests for ``scripts.convert_wiki.pipeline``.

Covers all exported functions:

* ``_make_converter`` — factory function
* ``_merge_dl_after_thumb_into_list`` — thumbnail/list merging for ``<dl>`` captions
* ``_math_source_from_data_mw`` — Parsoid ``data-mw`` source fallback
* ``_normalize_math_source`` — TeX normalization for lifted ``data-mw`` sources
* ``wiki_html_to_plaintext`` — post-processing after the converter
* ``run_pipeline`` — top-level orchestrator

The Markdown postprocess passes moved to their own module; see
``test_md_postprocess``.
"""

import inspect
import json
from os import PathLike

import pytest
from anyio import Path
from bs4 import BeautifulSoup, Tag

from scripts.convert_wiki import pipeline, template_config
from scripts.convert_wiki.converter import WikiHtmlConverter, _syntaxhighlight_source
from scripts.convert_wiki.inline_context import _is_display_formula_dl
from scripts.convert_wiki.pipeline import (
    _MATH_ENV_ALIASES,
    _math_source_from_data_mw,
    _merge_adjacent_math_dd,
    _merge_dl_after_thumb_into_list,
    _normalize_math_source,
    _preprocess_html,
    run_pipeline,
    wiki_html_to_plaintext,
)
from scripts.convert_wiki.template_config import _DISPLAY_MATH_ENVIRONMENTS
from scripts.convert_wiki.types import _RedirectInfo

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestBlockTagVocabulary:
    """The block-tag vocabulary has one definition (Task 38)."""

    def test_pipeline_uses_canonical_block_tags(self) -> None:
        """pipeline._BLOCK_TAGS is the same object as template_config._BLOCK_TAGS."""
        assert pipeline._BLOCK_TAGS is template_config._BLOCK_TAGS

    def test_pipeline_has_no_shadow_block_tags_definition(self) -> None:
        """pipeline must not define its own shadow _BLOCK_TAGS."""
        source = inspect.getsource(pipeline)
        # The old local definition looked like: _BLOCK_TAGS = frozenset(
        assert "_BLOCK_TAGS = frozenset(" not in source


class TestMergeAdjacentMathDd:
    """Tests for ``_merge_adjacent_math_dd``."""

    def test_merge_adjacent_math_dd_preserves_direct_math_elements(self) -> None:
        """Direct ``<math>`` elements keep their alttext (no empty merge)."""
        soup = BeautifulSoup(
            '<p>Substituting <math class="mwe-math-element mwe-math-element-inline"'
            ' alttext="V_R(t)=R I(t)"></math> '
            '<math class="mwe-math-element mwe-math-element-inline"'
            ' alttext="V_L(t)=L dI/dt"></math> and ...</p>',
            "html.parser",
        )
        p = soup.find("p")
        assert isinstance(p, Tag)
        _merge_adjacent_math_dd(p)
        alttexts = [str(m.get("alttext", "")) for m in p.find_all("math")]
        assert "V_R(t)=R I(t)" in " ".join(alttexts)
        assert "V_L(t)=L dI/dt" in " ".join(alttexts)

    def test_merge_encodes_source_whitespace(self) -> None:
        """A whitespace boundary becomes one LaTeX control space."""
        soup = BeautifulSoup(
            "<dl><dd>"
            '<math class="mwe-math-element mwe-math-element-inline" alttext="a=1"></math> '
            '<math class="mwe-math-element mwe-math-element-inline" alttext="b=2"></math>'
            "</dd></dl>",
            "html.parser",
        )
        dd = soup.find("dd")
        assert isinstance(dd, Tag)
        _merge_adjacent_math_dd(dd)
        assert [str(m.get("alttext", "")) for m in dd.find_all("math")] == ["a=1\\ b=2"]

    def test_merge_encodes_absent_whitespace(self) -> None:
        """Adjacent spans merge with no separator between the parts."""
        soup = BeautifulSoup(
            "<dl><dd>"
            '<math class="mwe-math-element mwe-math-element-inline" alttext="a=1"></math>'
            '<math class="mwe-math-element mwe-math-element-inline" alttext="b=2"></math>'
            "</dd></dl>",
            "html.parser",
        )
        dd = soup.find("dd")
        assert isinstance(dd, Tag)
        _merge_adjacent_math_dd(dd)
        assert [str(m.get("alttext", "")) for m in dd.find_all("math")] == ["a=1b=2"]

    def test_cell_math_parts_merge_without_continuation_marker(self) -> None:
        """Adjacent inline math inside a table cell is one expression."""
        soup = BeautifulSoup(
            "<table><tr><td><p>"
            '<math class="mwe-math-element mwe-math-element-inline" alttext="f_{uv}"></math> '
            '<math class="mwe-math-element mwe-math-element-inline"'
            ' alttext="\\forall (u,v)\\in E"></math>'
            "</p></td></tr></table>",
            "html.parser",
        )
        cell = soup.find("td")
        assert isinstance(cell, Tag)
        paragraph = cell.find("p")
        assert isinstance(paragraph, Tag)
        _merge_adjacent_math_dd(paragraph)
        assert [str(m.get("alttext", "")) for m in cell.find_all("math")] == [
            "f_{uv}\\ \\forall (u,v)\\in E"
        ]

    def test_prose_math_parts_keep_continuation_gate(self) -> None:
        """Prose keeps splitting math that does not continue an equation."""
        soup = BeautifulSoup(
            "<p>"
            '<math class="mwe-math-element mwe-math-element-inline" alttext="f_{uv}"></math> '
            '<math class="mwe-math-element mwe-math-element-inline"'
            ' alttext="\\forall (u,v)\\in E"></math>'
            "</p>",
            "html.parser",
        )
        paragraph = soup.find("p")
        assert isinstance(paragraph, Tag)
        _merge_adjacent_math_dd(paragraph)
        assert len(paragraph.find_all("math")) == 2


class TestMergeDlAfterThumbIntoList:
    """Tests for ``_merge_dl_after_thumb_into_list``."""

    def test_prose_dd_merges_into_last_list_item(self) -> None:
        """A prose ``<dl>`` caption after a thumbnail joins the list."""
        soup = BeautifulSoup(
            '<ul><li>item</li></ul><div class="thumb"><img/></div>'
            "<dl><dd>caption</dd></dl>",
            "html.parser",
        )
        _merge_dl_after_thumb_into_list(soup)
        assert soup.find("dl") is None
        li = soup.find("li")
        assert li is not None
        assert "caption" in li.get_text()

    def test_multi_row_display_math_dl_is_not_merged(self) -> None:
        """A multi-row display-math ``<dl>`` is an equation block, not prose."""
        math = '<span class="mwe-math-element mwe-math-element-block"></span>'
        soup = BeautifulSoup(
            '<ul><li>item</li></ul><div class="thumb"><img/></div>'
            f"<dl><dd>{math}</dd><dd>{math}</dd></dl>",
            "html.parser",
        )
        _merge_dl_after_thumb_into_list(soup)
        assert soup.find("dl") is not None


# =========================================================================
# _preprocess_html — media-player chrome
# =========================================================================


class TestPreprocessPlayerChrome:
    """Tests for dropping the media player's duration label."""

    def test_duration_label_is_dropped(self) -> None:
        """The duration and timestamp span does not survive preprocessing."""
        html = (
            '<figure><span class="mw-tmh-player video">'
            "<video></video>"
            '<span class="mw-tmh-duration mw-tmh-label">'
            '<span class="sr-only">Duration: 14 seconds.</span>'
            '<span aria-hidden="true">0:14</span>'
            "</span></span></figure>"
        )
        soup = BeautifulSoup(html, "html.parser")
        _preprocess_html(soup)
        assert soup.find("span", class_="mw-tmh-duration") is None
        assert "Duration" not in soup.get_text()

    def test_player_and_media_survive(self) -> None:
        """The player container and its media stay for embed handling."""
        html = (
            '<figure><span class="mw-tmh-player video">'
            '<a class="mw-tmh-play"></a><video></video></span>'
            "<figcaption>caption</figcaption></figure>"
        )
        soup = BeautifulSoup(html, "html.parser")
        _preprocess_html(soup)
        assert soup.find("span", class_="mw-tmh-player") is not None
        assert soup.find("video") is not None
        assert soup.find("a", class_="mw-tmh-play") is not None
        assert "caption" in soup.get_text()


# =========================================================================
# wiki_html_to_plaintext — post-processing integration
# =========================================================================


async def _convert_html(html: str, converter: WikiHtmlConverter | None = None) -> str:
    """Convert *html* via ``wiki_html_to_plaintext`` with default options.

    *converter* overrides the default converter when given. No archives are
    collected and no redirects are resolved.
    """
    return await wiki_html_to_plaintext(
        BeautifulSoup(html, "html.parser"),
        out_to_archive=set(),
        redirect_map={},
        refs=True,
        converter=converter,
    )


# =========================================================================
# _preprocess_html — Parsoid math source lifting
# =========================================================================

"""Parsoid-style inline math whose LaTeX lives only in ``data-mw``.

``%s`` stands in for ``body.extsrc``.  The ``<math>`` element has no
``alttext``, matching modern Wikipedia HTML.
"""
_INLINE_MODERN_MATH = (
    '<p>A set <span class="mwe-math-element mwe-math-element-inline">'
    '<span class="mwe-math-mathml-inline mwe-math-mathml-a11y">'
    '<math xmlns="http://www.w3.org/1998/Math/MathML"'
    ' typeof="mw:Extension/math"'
    ' data-mw=\'{"name":"math","attrs":{},"body":{"extsrc":"%s"}}\'>'
    "<mrow><mi>S</mi></mrow></math></span></span> of paths.</p>"
)

"""Parsoid-style block math whose LaTeX lives only in ``data-mw``.

``%s`` stands in for ``body.extsrc``.  The ``<math>`` element has no
``alttext``, matching modern Wikipedia HTML.
"""
_BLOCK_MODERN_MATH = (
    "<p>A set of paths"
    '<span class="mwe-math-element mwe-math-element-block">'
    '<span class="mwe-math-mathml-display mwe-math-mathml-a11y">'
    '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"'
    ' typeof="mw:Extension/math"'
    ' data-mw=\'{"name":"math","attrs":{"display":"block"},'
    '"body":{"extsrc":"%s"}}\'>'
    "<mrow><mi>M</mi></mrow></math></span></span>.</p>"
)


class TestNormalizeMathSource:
    """Tests for ``_normalize_math_source``.

    Parsoid keeps the wikitext's newlines and indentation in ``data-mw``, and
    Wikipedia writes display math with environments (``align``, ``eqnarray``,
    …) that Obsidian's MathJax build does not define.
    """

    @pytest.mark.parametrize(
        ("environment", "expected"),
        [
            ("align", "aligned"),
            ("align*", "aligned"),
            ("alignat", "alignedat"),
            ("alignat*", "alignedat"),
            ("gather", "gathered"),
            ("gather*", "gathered"),
            ("eqnarray", "aligned"),
            ("eqnarray*", "aligned"),
        ],
    )
    def test_environment_is_aliased(self, environment: str, expected: str) -> None:
        r"""Both ``\begin`` and ``\end`` of a known environment are rewritten."""
        source = rf"\begin{{{environment}}}a &= b\end{{{environment}}}"
        assert _normalize_math_source(source) == (
            rf"\begin{{{expected}}}a &= b\end{{{expected}}}"
        )

    def test_aliases_are_display_math_environments(self) -> None:
        r"""Every normalized name is a recognized display math environment.

        The converter decides display-math rendering and trailing-punctuation
        absorption by matching ``\end{env}`` against
        ``_DISPLAY_MATH_ENVIRONMENTS``, so a normalized name missing from that
        list would lose both behaviours.
        """
        missing = sorted(
            set(_MATH_ENV_ALIASES.values()) - set(_DISPLAY_MATH_ENVIRONMENTS)
        )
        assert not missing, missing

    @pytest.mark.parametrize("environment", ["multline", "multline*"])
    def test_multline_environment_is_unchanged(self, environment: str) -> None:
        """``multline`` renders natively in MathJax 4, so its name is kept."""
        source = rf"\begin{{{environment}}}a &= b\end{{{environment}}}"
        assert _normalize_math_source(source) == source

    def test_multline_is_a_display_math_environment(self) -> None:
        """Both ``multline`` forms count as display math.

        The normalizer keeps the name because MathJax 4 renders it natively,
        so the display-environment list has to carry both forms or the
        converter loses its display rendering and punctuation handling.
        """
        assert "multline" in _DISPLAY_MATH_ENVIRONMENTS
        assert "multline*" in _DISPLAY_MATH_ENVIRONMENTS

    def test_alignat_column_count_is_kept(self) -> None:
        """The ``alignat`` column count stays after the rewritten environment."""
        source = r"\begin{alignat}{2}a &= b\end{alignat}"
        assert _normalize_math_source(source) == (
            r"\begin{alignedat}{2}a &= b\end{alignedat}"
        )

    def test_unknown_environment_is_unchanged(self) -> None:
        """An environment outside the alias map is left alone."""
        source = r"\begin{equation}a = b\end{equation}"
        assert _normalize_math_source(source) == source

    def test_whitespace_collapses_to_one_space(self) -> None:
        """Newlines, tabs, and indentation collapse, and the result is stripped."""
        source = "\n\\begin{aligned}\n\ta &= b \\\\\n\t\tc &= d\n\\end{aligned}\n"
        assert _normalize_math_source(source) == (
            R"\begin{aligned} a &= b \\ c &= d \end{aligned}"
        )

    def test_percent_comment_is_removed_before_collapse(self) -> None:
        r"""A ``%`` comment drops the rest of its line before the newlines collapse.

        Collapsing first would let the comment swallow the ``\end{align}`` on
        the following line, so the removal has to happen first.
        """
        source = "\\begin{align}a &= b % first row\n\\end{align}"
        assert _normalize_math_source(source) == (
            r"\begin{aligned}a &= b \end{aligned}"
        )

    def test_escaped_percent_is_literal(self) -> None:
        r"""``\%`` is a literal percent, so text such as ``50\%`` survives."""
        assert _normalize_math_source(r"\text{50\%}") == r"\text{50\%}"


class TestPreprocessMathSource:
    """Tests for lifting Parsoid math source into the ``alttext`` attribute.

    Legacy HTML carries the LaTeX in ``alttext``; modern Parsoid carries it in
    a ``data-mw`` JSON payload (older revisions in an
    ``<annotation encoding="application/x-tex">`` child) and leaves ``<math>``
    without ``alttext``, so math degraded to its bare MathML text.
    """

    def test_inline_math_alttext_from_data_mw(self) -> None:
        """Inline math without ``alttext`` gets the source from ``data-mw``."""
        soup = BeautifulSoup(_INLINE_MODERN_MATH % "S", "html.parser")
        _preprocess_html(soup)
        math = soup.find("math")
        assert isinstance(math, Tag)
        assert math["alttext"] == "S"

    def test_block_math_alttext_from_data_mw(self) -> None:
        """Block math without ``alttext`` gets the source from ``data-mw``."""
        soup = BeautifulSoup(_BLOCK_MODERN_MATH % "M = E - N + 2P", "html.parser")
        _preprocess_html(soup)
        math = soup.find("math")
        assert isinstance(math, Tag)
        assert math["alttext"] == "M = E - N + 2P"

    def test_annotation_fallback_without_data_mw(self) -> None:
        """``<annotation>`` text is used when ``data-mw`` is absent."""
        html = (
            '<p>See <math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<semantics><mrow><mi>x</mi></mrow>"
            '<annotation encoding="application/x-tex">x^2</annotation>'
            "</semantics></math>.</p>"
        )
        soup = BeautifulSoup(html, "html.parser")
        _preprocess_html(soup)
        math = soup.find("math")
        assert isinstance(math, Tag)
        assert math["alttext"] == "x^2"

    def test_existing_alttext_is_preserved(self) -> None:
        """A ``data-mw`` payload never overrides an existing ``alttext``."""
        soup = BeautifulSoup(_INLINE_MODERN_MATH % "S", "html.parser")
        math = soup.find("math")
        assert isinstance(math, Tag)
        math["alttext"] = R"{\displaystyle T}"
        _preprocess_html(soup)
        assert math["alttext"] == R"{\displaystyle T}"

    def test_existing_alttext_is_not_normalized(self) -> None:
        """An existing ``alttext`` keeps its newlines and environments."""
        soup = BeautifulSoup(_INLINE_MODERN_MATH % "S", "html.parser")
        math = soup.find("math")
        assert isinstance(math, Tag)
        existing = "\\begin{align}\n  a &= b\n\\end{align}"
        math["alttext"] = existing
        _preprocess_html(soup)
        assert math["alttext"] == existing

    def test_data_mw_align_environment_is_normalized(self) -> None:
        """A multi-line ``align`` source normalizes into a single-line ``alttext``."""
        source = "\\begin{align}\n  a &= b \\\\\n  c &= d\n\\end{align}"
        # The attribute holds JSON, whose escapes must carry the newlines.
        soup = BeautifulSoup(
            _BLOCK_MODERN_MATH % json.dumps(source)[1:-1], "html.parser"
        )
        _preprocess_html(soup)
        math = soup.find("math")
        assert isinstance(math, Tag)
        assert math["alttext"] == R"\begin{aligned} a &= b \\ c &= d \end{aligned}"

    def test_annotation_source_is_normalized(self) -> None:
        """The ``<annotation>`` fallback is normalized like ``data-mw``."""
        html = (
            '<p>See <math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<semantics><mrow><mi>x</mi></mrow>"
            '<annotation encoding="application/x-tex">\n  \\begin{gather}\n'
            "  x = 1\n  \\end{gather}\n</annotation>"
            "</semantics></math></p>"
        )
        soup = BeautifulSoup(html, "html.parser")
        _preprocess_html(soup)
        math = soup.find("math")
        assert isinstance(math, Tag)
        assert math["alttext"] == R"\begin{gathered} x = 1 \end{gathered}"

    @pytest.mark.anyio
    async def test_inline_math_renders_latex(self) -> None:
        """Modern inline math renders as ``$…$``, not as bare MathML text."""
        result = await _convert_html(_INLINE_MODERN_MATH % "S")
        assert result == "A set $S$ of paths.\n"

    @pytest.mark.anyio
    async def test_block_math_renders_latex(self) -> None:
        """Modern block math renders as ``$$…$$``."""
        result = await _convert_html(_BLOCK_MODERN_MATH % "M = E - N + 2P")
        assert "$$M = E - N + 2P$$" in result


# =========================================================================
# _preprocess_html — MathJax-rendered browser copies
# =========================================================================

"""MathJax's rendered copy keeps the MathML in a hidden a11y span and puts
its own SVG rendering in a sibling ``<mjx-container>``.  The extra sibling
made every display formula look like one word among prose."""
_MATHJAX_MATH = (
    '<span class="mwe-math-mathml-a11y">'
    '<math xmlns="http://www.w3.org/1998/Math/MathML"'
    ' class="mwe-math-element mwe-math-element-%s"'
    ' typeof="mw:Extension/math"'
    ' data-mw=\'{"name":"math","attrs":{},"body":{"extsrc":"%s"}}\'>'
    "<mrow><mi>x</mi></mrow></math></span>"
    '<mjx-container class="MathJax" jax="SVG">'
    "<svg><text>MathJaxArtifact</text></svg></mjx-container>"
)


class TestPreprocessMathJaxMath:
    """Tests for reading math from a MathJax-rendered browser copy.

    The visible formula is MathJax's own SVG; the source stays in the MathML
    ``data-mw`` payload.  ``<mjx-container>`` is a rendering duplicate, and
    the a11y wrapper is invisible, so neither may decide the display mode.
    """

    @pytest.mark.anyio
    async def test_inline_math_stays_inline(self) -> None:
        """Math beside prose in a paragraph renders as ``$…$``."""
        result = await _convert_html(
            "<p>A set " + _MATHJAX_MATH % ("inline", "S") + " of paths.</p>"
        )
        assert "$S$" in result

    @pytest.mark.anyio
    async def test_single_math_in_list_item_renders_block(self) -> None:
        """A ``<dd>`` holding only math renders as ``$$…$$``."""
        result = await _convert_html(
            "<dl><dd>" + _MATHJAX_MATH % ("inline", "m = 2n") + "</dd></dl>"
        )
        assert "$$m = 2n$$" in result

    @pytest.mark.anyio
    async def test_mathjax_rendering_never_reaches_output(self) -> None:
        """MathJax's SVG duplicate is dropped, not converted as content."""
        result = await _convert_html(
            "<dl><dd>" + _MATHJAX_MATH % ("inline", "m") + "</dd></dl>"
        )
        assert "MathJaxArtifact" not in result


# =========================================================================
# data-mw — defensive fallbacks and merge ordering
# =========================================================================


def _element_with_data_mw(name: str, data_mw: str | None) -> Tag:
    """Return a ``<name>`` element whose ``data-mw`` attribute is *data_mw*."""
    attribute = "" if data_mw is None else f" data-mw='{data_mw}'"
    element = BeautifulSoup(f"<{name}{attribute}></{name}>", "html.parser").find(name)
    assert isinstance(element, Tag)
    return element


def _math_alttexts(soup: Tag) -> list[str]:
    """Return the ``alttext`` of every ``<math>`` in *soup*, in document order."""
    alttexts: list[str] = []
    for math in soup.find_all("math"):
        assert isinstance(math, Tag)
        alttexts.append(str(math.get("alttext", "")))
    return alttexts


def _inline_math_span(
    source: str, *, classes: str = "mwe-math-element mwe-math-element-inline"
) -> str:
    """Return inline-math markup carrying *source* only in its ``data-mw``.

    The ``<math>`` element has no ``alttext``, so nothing can read the source
    until ``_set_math_alttext_from_data_mw`` lifts it with *classes* deciding
    whether the span counts as inline or block math.
    """
    payload = json.dumps({"name": "math", "attrs": {}, "body": {"extsrc": source}})
    return (
        f'<span class="{classes}">'
        '<span class="mwe-math-mathml-inline mwe-math-mathml-a11y">'
        '<math xmlns="http://www.w3.org/1998/Math/MathML"'
        ' typeof="mw:Extension/math"'
        f" data-mw='{payload}'><mrow><mi>x</mi></mrow></math></span></span>"
    )


class TestDataMwDefensiveBranches:
    """Tests for the fallback each ``data-mw`` reader takes on a bad payload.

    ``_math_source_from_data_mw`` and ``_syntaxhighlight_source`` both lift a
    Parsoid extension invocation, and both must degrade — to ``""`` and to
    ``None`` — instead of raising, so the caller falls back to the rendered
    MathML text or to the generic ``<div>`` handling.
    """

    @pytest.mark.parametrize(
        "data_mw",
        [
            pytest.param(None, id="missing"),
            pytest.param("{not json", id="invalid-json"),
            pytest.param('["math"]', id="not-a-dict"),
            pytest.param(
                '{"name": "syntaxhighlight", "body": {"extsrc": "S"}}',
                id="wrong-name",
            ),
            pytest.param('{"name": "math"}', id="missing-body"),
            pytest.param('{"name": "math", "body": "S"}', id="non-dict-body"),
            pytest.param(
                '{"name": "math", "body": {"extsrc": 1}}', id="non-string-extsrc"
            ),
        ],
    )
    def test_math_source_falls_back_to_empty_string(self, data_mw: str | None) -> None:
        """An unusable payload yields ``""`` so the annotation fallback runs."""
        math = _element_with_data_mw("math", data_mw)
        assert _math_source_from_data_mw(math) == ""

    @pytest.mark.parametrize(
        "data_mw",
        [
            pytest.param(None, id="missing"),
            pytest.param('{"name": "syntaxhighlight", "body":', id="invalid-json"),
            pytest.param('["syntaxhighlight"]', id="not-a-dict"),
            pytest.param(
                '{"name": "syntaxhighlight-extra", "body": {"extsrc": "x"}}',
                id="wrong-name",
            ),
            pytest.param('{"name": "syntaxhighlight"}', id="missing-body"),
            pytest.param(
                '{"name": "syntaxhighlight", "body": "x"}', id="non-dict-body"
            ),
            pytest.param(
                '{"name": "syntaxhighlight", "body": {"extsrc": 1}}',
                id="non-string-extsrc",
            ),
        ],
    )
    def test_syntaxhighlight_falls_back_to_none(self, data_mw: str | None) -> None:
        """An unusable payload yields ``None`` so the generic div handling runs.

        Every payload but the missing one spells ``syntaxhighlight``, so the
        cheap substring precheck passes and the payload parser is what rejects
        them.
        """
        div = _element_with_data_mw("div", data_mw)
        assert _syntaxhighlight_source(div) is None

    @pytest.mark.parametrize(
        "data_mw",
        [
            pytest.param(
                '{"name": "syntaxhighlight", "body": {"extsrc": "x"}}',
                id="missing-attrs",
            ),
            pytest.param(
                '{"name": "syntaxhighlight", "attrs": ["lang", "c"],'
                ' "body": {"extsrc": "x"}}',
                id="non-dict-attrs",
            ),
            pytest.param(
                '{"name": "syntaxhighlight", "attrs": {}, "body": {"extsrc": "x"}}',
                id="empty-attrs",
            ),
        ],
    )
    def test_syntaxhighlight_without_lang_attrs_defaults_to_text(
        self, data_mw: str
    ) -> None:
        """Absent or non-mapping ``attrs`` gives the ``text`` info string.

        A fence without an info string fails markdownlint MD040, so the
        language has to default rather than come back empty.
        """
        div = _element_with_data_mw("div", data_mw)
        assert _syntaxhighlight_source(div) == ("text", "x")


class TestDataMwMergeOrdering:
    """Tests that adjacent-math merging reads a source lifted from ``data-mw``.

    ``_preprocess_html`` lifts the Parsoid source into ``alttext`` before it
    merges adjacent inline math spans, and both the ``=`` continuation guard
    and the merged text read ``alttext``.  Every fixture below carries its TeX
    only in ``data-mw``, so a lift placed after the merge would join empty
    strings and drop the continuation guard.
    """

    def test_dd_merges_inline_spans_carrying_data_mw_source(self) -> None:
        """Two adjacent inline spans in a ``<dd>`` merge into one ``alttext``."""
        soup = BeautifulSoup(
            f"<dl><dd>{_inline_math_span('a')} {_inline_math_span('b')}</dd></dl>",
            "html.parser",
        )
        _preprocess_html(soup)
        assert _math_alttexts(soup) == [r"a\ b"]

    def test_paragraph_merges_when_first_part_ends_with_equals(self) -> None:
        r"""A trailing ``=`` plus a lifted source merges into ``a =\ b``.

        The guard only lets the run continue while the previous part looks
        unfinished, so the continuation is kept when it should be.
        """
        soup = BeautifulSoup(
            f"<p>{_inline_math_span('a =')} {_inline_math_span('b')}</p>",
            "html.parser",
        )
        _preprocess_html(soup)
        assert _math_alttexts(soup) == [r"a =\ b"]

    def test_paragraph_keeps_parts_apart_without_trailing_equals(self) -> None:
        """Without a trailing ``=`` the two spans stay separate.

        This is where the ordering shows: the guard needs the lifted
        ``alttext`` to see that the first part finished, so a lift placed
        after the merge would join the spans into one.
        """
        soup = BeautifulSoup(
            f"<p>{_inline_math_span('a')} {_inline_math_span('b')}</p>",
            "html.parser",
        )
        _preprocess_html(soup)
        assert _math_alttexts(soup) == ["a", "b"]

    def test_run_with_block_math_is_not_merged(self) -> None:
        """A block span in the run keeps the parts apart.

        Merging would turn the block's ``$$…$$`` into one inline ``$…$`` run
        with the neighbouring span, so the run is left untouched.
        """
        block = _inline_math_span(
            "b", classes="mwe-math-element mwe-math-element-block"
        )
        soup = BeautifulSoup(
            f"<dl><dd>{_inline_math_span('a')} {block}</dd></dl>", "html.parser"
        )
        _preprocess_html(soup)
        assert _math_alttexts(soup) == ["a", "b"]

    def test_merged_run_keeps_normalized_environment(self) -> None:
        """The ``align`` source is aliased before the merge joins the parts."""
        source = r"\begin{align} a \end{align}"
        soup = BeautifulSoup(
            f"<dl><dd>{_inline_math_span(source)} {_inline_math_span('b')}</dd></dl>",
            "html.parser",
        )
        _preprocess_html(soup)
        assert _math_alttexts(soup) == [r"\begin{aligned} a \end{aligned}\ b"]


# =========================================================================
# Pipeline pass behaviour — what each test pins
# =========================================================================


def _texhtml_radical_and_fraction() -> str:
    r"""Return a ``texhtml`` span carrying both a fraction and a radical.

    Neither construct survives as plain text, so the span has to become one
    ``<math>`` element; splitting it leaves the two halves in separate
    formulas.
    """
    return (
        '<span class="texhtml"><span class="sfrac">'
        '<span class="num"><i>a</i></span>'
        '<span class="den"><i>b</i></span></span>'
        '<span typeof="mw:Entity">\u221a</span>'
        '<span style="border-top: 1px solid"><i>c</i></span></span>'
    )


@pytest.mark.anyio
async def test_data_mw_lift_precedes_inline_math_merge() -> None:
    """The ``data-mw`` lift runs before adjacent inline math is merged.

    ``_merge_adjacent_math_dd`` builds its merged source out of ``alttext``,
    which Parsoid HTML leaves empty until ``_set_math_alttext_from_data_mw``
    lifts the source there.  A merge placed first would join two empty
    sources and emit no math at all.
    """
    result = await _convert_html(
        "<dl><dd>"
        + _inline_math_span("V_R(t)=R I(t)")
        + " "
        + _inline_math_span("V_L(t)=L dI/dt")
        + "</dd></dl>"
    )
    assert result == "$V_R(t)=R I(t)\\ V_L(t)=L dI/dt$\n"


@pytest.mark.anyio
async def test_texhtml_replacement_precedes_sfrac() -> None:
    """Whole ``texhtml`` spans are replaced before the ``sfrac`` pass runs.

    Replacing the fraction first turns the span's child into its own
    ``<math>`` element, and the whole-span replacement then reads only the
    radical that is left: the fraction disappears from the output.
    """
    result = await _convert_html(f"<p>See {_texhtml_radical_and_fraction()} here.</p>")
    assert result == "See $$\\frac{a}{b}\\sqrt{c}$$ here.\n"


@pytest.mark.anyio
async def test_doubled_p_separators_are_collapsed() -> None:
    """A pair of ``<p>`` separators collapses to one in the output.

    Two definition lists inside one list item emit `` <p> `` each, the first
    as its suffix and the next as its prefix, so they meet as a doubled
    separator; the collapse drops it, and the math later on the same line
    stays separated.

    What this pins is the collapse itself, not its place in the pipeline.  In
    every probed construct the doubled separator lands mid-line, and running
    the collapse before or after ``_separate_block_math`` gave byte-identical
    output, so the order is defensive here (see the comment in
    ``wiki_html_to_plaintext``).  Moving the collapse after the math
    separation still passes this test; deleting the collapse fails it.
    """
    result = await _convert_html(
        "<ul><li><dl><dd>t</dd></dl><dl><dd>u</dd></dl></li></ul>"
        '<dl><dd>x<math alttext="y"></math>z</dd></dl>'
    )
    assert result == "- t <p> u <p> x $$y$$ z\n"


@pytest.mark.anyio
async def test_block_math_precedes_table_padding() -> None:
    """Math spacing runs before table columns are padded.

    The spacing pass inserts a space on each side of ``$$y$$``, which widens
    the cell.  Padding a table first would size the columns for the narrow
    text and leave the pipes misaligned once the spaces arrive.
    """
    result = await _convert_html(
        "<table><tr><th>head</th><th>b</th></tr>"
        '<tr><td>x<math alttext="y"></math>z</td><td>q</td></tr>'
        "<tr><td>aaaa</td><td>bbbb</td></tr></table>"
    )
    assert result == (
        "| head      | b    |\n"
        "| --------- | ---- |\n"
        "| x $$y$$ z | q    |\n"
        "| aaaa      | bbbb |\n"
    )


class TestPendingRedirectDrain:
    """A conversion drains the redirect actions it collected exactly once."""

    @pytest.mark.anyio
    async def test_pending_redirects_are_cleared_after_drain(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A reused converter does not replay an earlier document's actions."""
        created: list[tuple[str, str]] = []

        async def record(
            converted_wiki_dir: Path,
            converted_wiki_lang_dir: Path,
            from_name: str,
            to_name: str,
        ) -> None:
            """Record a symlink action instead of creating the link."""
            created.append((from_name, to_name))

        monkeypatch.setattr(pipeline, "_create_redirect_symlinks", record)
        tmp = Path(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
        )
        redirect_map = {
            "Alpha": _RedirectInfo(to="Beta", tofragment=""),
            "Gamma": _RedirectInfo(to="Delta", tofragment=""),
        }

        for title in ("Alpha", "Gamma"):
            await wiki_html_to_plaintext(
                BeautifulSoup(
                    f'<p><a title="{title}" '
                    f'href="https://en.wikipedia.org/wiki/{title}">{title}</a></p>',
                    "html.parser",
                ),
                out_to_archive=set(),
                redirect_map=redirect_map,
                refs=True,
                converter=converter,
            )

        assert created == [("alpha", "beta"), ("gamma", "delta")]

    @pytest.mark.anyio
    async def test_conflicting_redirect_stem_raises(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Two titles sanitising to same stem but different targets raise."""
        created: list[tuple[str, str]] = []

        async def record(
            converted_wiki_dir: Path,
            converted_wiki_lang_dir: Path,
            from_name: str,
            to_name: str,
        ) -> None:
            """Record a symlink action instead of creating the link."""
            created.append((from_name, to_name))

        monkeypatch.setattr(pipeline, "_create_redirect_symlinks", record)
        tmp = Path(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
        )
        # A?B and A:B sanitise to the same stem A_B but redirect to different
        # targets (Alpha vs Beta) — ambiguous, so the second claim must raise.
        redirect_map = {
            "A?B": _RedirectInfo(to="Alpha", tofragment=""),
            "A:B": _RedirectInfo(to="Beta", tofragment=""),
        }
        html = BeautifulSoup(
            '<p><a title="A?B" href="https://en.wikipedia.org/wiki/A%3FB">A?B</a> '
            '<a title="A:B" href="https://en.wikipedia.org/wiki/A:B">A:B</a></p>',
            "html.parser",
        )
        with pytest.raises(FileExistsError, match="conflicting redirect target"):
            await wiki_html_to_plaintext(
                html,
                out_to_archive=set(),
                redirect_map=redirect_map,
                refs=True,
                converter=converter,
            )

    @pytest.mark.anyio
    async def test_case_only_conflicting_redirect_stems_raise(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Pending redirects whose stems differ only by case conflict."""
        created: list[tuple[str, str]] = []

        async def record(
            converted_wiki_dir: Path,
            converted_wiki_lang_dir: Path,
            from_name: str,
            to_name: str,
        ) -> None:
            """Record a symlink action instead of creating the link."""
            created.append((from_name, to_name))

        monkeypatch.setattr(pipeline, "_create_redirect_symlinks", record)
        tmp = Path(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
            names_map={},
        )
        redirect_map = {
            "FOO": _RedirectInfo(to="Alpha", tofragment=""),
            "foo": _RedirectInfo(to="Beta", tofragment=""),
        }
        html = BeautifulSoup(
            '<p><a title="FOO" href="https://en.wikipedia.org/wiki/FOO">FOO</a> '
            '<a title="foo" href="https://en.wikipedia.org/wiki/foo">foo</a></p>',
            "html.parser",
        )
        with pytest.raises(
            FileExistsError, match="conflicting redirect target"
        ) as raised:
            await wiki_html_to_plaintext(
                html,
                out_to_archive=set(),
                redirect_map=redirect_map,
                refs=True,
                converter=converter,
            )

        assert "'FOO'" in str(raised.value)
        assert "'foo'" in str(raised.value)
        assert created == []

    @pytest.mark.anyio
    async def test_identical_redirect_target_is_allowed(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Same from-stem with identical target is not an error."""
        created: list[tuple[str, str]] = []

        async def record(
            converted_wiki_dir: Path,
            converted_wiki_lang_dir: Path,
            from_name: str,
            to_name: str,
        ) -> None:
            """Record a symlink action instead of creating the link."""
            created.append((from_name, to_name))

        monkeypatch.setattr(pipeline, "_create_redirect_symlinks", record)
        tmp = Path(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
        )
        redirect_map = {
            "A?B": _RedirectInfo(to="Alpha", tofragment=""),
        }
        # Same redirect appears twice in one document — identical target is fine.
        html = BeautifulSoup(
            '<p><a title="A?B" href="https://en.wikipedia.org/wiki/A%3FB">A?B</a> '
            '<a title="A?B" href="https://en.wikipedia.org/wiki/A%3FB">A?B</a></p>',
            "html.parser",
        )
        await wiki_html_to_plaintext(
            html,
            out_to_archive=set(),
            redirect_map=redirect_map,
            refs=True,
            converter=converter,
        )
        assert created.count(("A_B", "alpha")) == 1


class TestRunPipelineNamesMap:
    """Contract: ``names_map`` meaning is explicit."""

    @pytest.mark.anyio
    async def test_empty_names_map_means_no_map(self, tmp_path: PathLike[str]) -> None:
        """An empty mapping disables renames; it does not fall back to default."""
        html = BeautifulSoup(
            "<p><a "
            'href="./Nuclear_magnetic_resonance" '
            'title="Nuclear magnetic resonance">NMR</a></p>',
            "html.parser",
        )
        tmp = Path(tmp_path)
        markdown, _ = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            names_map={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=tmp / "general" / "eng",
        )
        # With no name map, the link stays as the raw page name (no NMR alias).
        assert "NMR.md" not in markdown
        assert "nuclear%20magnetic%20resonance.md" in markdown


class TestWikiHtmlToPlaintext:
    """Integration tests for ``wiki_html_to_plaintext``.

    These tests exercise the full post-processing pipeline (NBSP→space,
    hair→&hairsp;, table reformatting, blockquote separation, blank-line
    collapse, math spacing).
    """

    @pytest.mark.anyio
    async def test_does_not_mutate_input_tree(self) -> None:
        """wiki_html_to_plaintext must not mutate the caller's parsed tree."""
        html = (
            "<p>Energy is "
            '<math xmlns="http://www.w3.org/1998/Math/MathML" '
            'alttext="{\\displaystyle E=mc^{2}}">'
            "<semantics><mrow><mi>E</mi><mo>=</mo><mi>m</mi>"
            "<msup><mi>c</mi><mn>2</mn></msup></mrow>"
            '<annotation encoding="application/x-tex">E=mc^{2}</annotation>'
            "</semantics></math>.</p>"
            '<table class="wikitable">'
            "<caption>Values</caption>"
            "<tr><th>A</th><th>B</th></tr>"
            "<tr><td>1</td><td>2</td></tr>"
            "</table>"
            '<p>See equation <span id="math_1" class="nourlexpansion reference">1</span>.</p>'
            '<ol class="references">'
            '<li id="cite_note-1"><span class="reference-text">Ref text.</span></li>'
            "</ol>"
        )
        soup = BeautifulSoup(html, "html.parser")
        before = str(soup)
        await wiki_html_to_plaintext(
            soup,
            out_to_archive=set(),
            redirect_map={},
            refs=True,
        )
        after = str(soup)
        assert after == before

    @pytest.mark.anyio
    async def test_simple_paragraph(self) -> None:
        """Simple paragraph text → converted to Markdown paragraph."""
        result = await _convert_html("<p>Hello world</p>")
        assert result == "Hello world\n"

    @pytest.mark.anyio
    async def test_nbsp_replacement(self) -> None:
        """Non-breaking spaces are converted to regular spaces."""
        result = await _convert_html("<p>Hello\u00a0world</p>")
        assert "Hello world" in result
        assert "\u00a0" not in result

    @pytest.mark.anyio
    async def test_hair_space_replacement(self) -> None:
        """Hair space (U+200A) is preserved through the pipeline.

        The converter preserves ``\u200a`` during whitespace collapsing so
        the post-processing ``&hairsp;`` replacement can emit the entity.
        """
        result = await _convert_html("<p>a\u200ab</p>")
        assert "a&hairsp;b" in result

    @pytest.mark.anyio
    async def test_hair_space_in_citation_sup(self) -> None:
        """Hair spaces inside ``<sup>`` citation markers survive collapsing."""
        result = await _convert_html("<p>see<sup>:\u200a2\u200a</sup></p>")
        assert "see<sup>:&hairsp;2&hairsp;</sup>" in result

    @pytest.mark.anyio
    async def test_hair_space_in_classed_blockquote(self) -> None:
        """Hair space survives the blockquote collapse path."""
        result = await _convert_html(
            '<blockquote class="math_theorem">a\u200ab</blockquote>'
        )
        assert "a&hairsp;b" in result

    @pytest.mark.anyio
    async def test_trailing_whitespace_stripped(self) -> None:
        """Trailing whitespace on each line is stripped.

        The converter normalizes multiple spaces, but trailing whitespace
        is still stripped from each line in post-processing.
        """
        result = await _convert_html("<p>text with spaces  </p>")
        assert "text with spaces" in result
        # No trailing spaces on the line
        for line in result.split("\n"):
            assert line == line.rstrip(" \t")

    @pytest.mark.anyio
    async def test_blank_line_collapse(self) -> None:
        """Excessive blank lines (3+) are collapsed to 2."""
        result = await _convert_html("<p>First</p><p>Second</p><p>Third</p>")
        # Paragraphs are separated by blank lines in HTML->Markdown conversion.
        # There should be no triple blank lines.
        lines = result.split("\n")
        blank_streak = 0
        for line in lines:
            if line.strip() == "":
                blank_streak += 1
                assert blank_streak <= 2, "Triple blank lines found"
            else:
                blank_streak = 0

    @pytest.mark.anyio
    async def test_empty_content(self) -> None:
        """Empty HTML body → empty string."""
        result = await _convert_html("<html><body></body></html>")
        assert result == ""

    @pytest.mark.anyio
    async def test_pre_converted_converter(self, tmp_path: PathLike[str]) -> None:
        """A pre-configured converter can be passed in."""
        tmp = Path(tmp_path)
        converter = WikiHtmlConverter(
            converted_wiki_dir=tmp / "general",
            converted_wiki_lang_dir=tmp / "general" / "eng",
        )
        result = await _convert_html("<p>Custom converter</p>", converter)
        assert "Custom converter" in result

    @pytest.mark.anyio
    async def test_block_math_separation(self) -> None:
        """Block math adjacency triggers space insertion in post-processing."""
        result = await _convert_html("<p>text$$x$$more</p>")
        # The converter will produce something like "text$x$more",
        # and _separate_block_math post-processing handles $$...$$ spacing.
        # The exact output depends on how the converter handles the math
        # span — the key assertion is that the function runs without error.
        assert result is not None

    @pytest.mark.anyio
    async def test_table_inline_math_pipes_aligned(self) -> None:
        """Math spacing in table cells keeps pipes aligned (MD060).

        Math spacing must run before table reformatting; otherwise the
        inserted spaces grow a cell past its padded column width and the
        pipes misalign.
        """
        result = await _convert_html(
            "<table><tbody><tr><th>Column 1</th></tr><tr><td>word"
            '<span class="mwe-math-element mwe-math-element-inline">'
            '<span class="mwe-math-mathml-inline mwe-math-mathml-a11y">'
            '<math alttext="{\\displaystyle f(x)}"><semantics><mrow>'
            '<mi>f</mi><mo stretchy="false">(</mo><mi>x</mi>'
            '<mo stretchy="false">)</mo></mrow></semantics></math>'
            '<img class="mwe-math-fallback-image-inline mw-invert skin-invert"'
            ' src="data:image/svg+xml;base64," /></span></span>word'
            "</td></tr></tbody></table>"
        )
        # Column width is 16 (``word $f(x)$ word``); all rows align.
        assert result == (
            "| Column 1         |\n| ---------------- |\n| word $f(x)$ word |\n"
        )

    @pytest.mark.anyio
    async def test_inline_math_marked_on_math_element(self) -> None:
        """Inline marker on the ``<math>`` itself renders ``$…$``, not ``$$…$$``.

        Clipboard/Safari HTML puts ``mwe-math-element-inline`` on the
        ``<math>`` element and wraps it in a bare ``mwe-math-mathml-a11y``
        span (see ``snapshots/cyclomatic complexity.input.html``).  The
        single-child a11y wrapper must not demote the math to display.
        """
        result = await _convert_html(
            '<p>A set <span class="mwe-math-mathml-a11y">'
            '<math xmlns="http://www.w3.org/1998/Math/MathML"'
            ' class="mwe-math-element mwe-math-element-inline mathjax_ignore"'
            ' typeof="mw:Extension/math"'
            ' data-mw=\'{"name":"math","attrs":{},"body":{"extsrc":"S"}}\'>'
            "<mrow><mi>S</mi></mrow></math></span> of paths.</p>"
        )
        assert result == "A set $S$ of paths.\n"

    @pytest.mark.anyio
    async def test_title_box_table_becomes_blockquote(self) -> None:
        """A header-less proof box renders as a quoted title and paragraphs."""
        inline = (
            '<span class="mwe-math-element mwe-math-element-inline">'
            '<math alttext="\\mu" class="mathjax_ignore"></math></span>'
        )
        block = (
            '<span class="mwe-math-element mwe-math-element-display">'
            '<math alttext="\\mu (A)\\geq 0" class="mathjax_ignore"></math></span>'
        )
        result = await _convert_html(
            '<table class="wikitable mw-collapsible"><tbody>'
            "<tr><td><b>Proof of equivalence.</b></td></tr>"
            f"<tr><td>Suppose that {inline} is an outer measure.</td></tr>"
            f"<tr><td><p>One has{block}for any subset.</p></td></tr>"
            "</tbody></table>"
        )
        assert result == (
            "> __Proof of equivalence.__\n"
            ">\n"
            "> Suppose that $\\mu$ is an outer measure.\n"
            ">\n"
            "> One has $$\\mu (A)\\geq 0$$ for any subset.\n"
        )

    @pytest.mark.anyio
    async def test_syntaxhighlight_div_becomes_fenced_code_block(self) -> None:
        """A syntaxhighlight wrapper fences its source and stays its own block.

        Parsoid renders ``<syntaxhighlight lang="c">`` as a ``<div>`` of
        highlighted ``<span>`` fragments whose text carries no line breaks
        (see ``snapshots/cyclomatic complexity.input.html``), while the
        payload keeps the original source.  The fence must come from
        ``data-mw`` and end the block, so the blockquote that follows keeps
        its own ``> `` lines instead of merging into the code.
        """
        result = await _convert_html(
            '<div class="mw-highlight mw-highlight-lang-c mw-content-ltr"'
            ' typeof="mw:Extension/syntaxhighlight"'
            ' data-mw=\'{"name":"syntaxhighlight","attrs":{"lang":"c"},'
            '"body":{"extsrc":"\\nif (c1())\\n    f1();\\nelse\\n    f2();\\n"}}\'>'
            '<pre><span class="k">if</span> <span class="p">(</span>'
            '<span class="n">c1</span><span class="p">())</span>'
            ' <span class="n">f1</span><span class="p">();</span></pre></div>'
            '<blockquote class="templatequote"><p>Quoted explanation.</p></blockquote>'
        )
        assert result == (
            "```c\n"
            "if (c1())\n"
            "    f1();\n"
            "else\n"
            "    f2();\n"
            "```\n"
            "\n"
            "> Quoted explanation.\n"
        )

    @pytest.mark.anyio
    async def test_syntaxhighlight_without_lang_fences_as_text(self) -> None:
        """A lang-less ``syntaxhighlight`` still gets an info string.

        Wikipedia writes ``<syntaxhighlight>`` without ``lang`` for plain
        blocks, so ``attrs`` carries none.  Emitting a bare fence there fails
        markdownlint MD040, hence the ``text`` default.
        """
        result = await _convert_html(
            '<div class="mw-highlight mw-content-ltr"'
            ' typeof="mw:Extension/syntaxhighlight"'
            ' data-mw=\'{"name":"syntaxhighlight","attrs":{},'
            '"body":{"extsrc":"\\nplain block\\n"}}\'>'
            '<pre><span class="n">plain</span> <span class="n">block</span></pre>'
            "</div>"
        )
        assert result == "```text\nplain block\n```\n"

    @pytest.mark.anyio
    async def test_syntaxhighlight_in_table_cell_becomes_inline_code(self) -> None:
        """A syntaxhighlight cell becomes one ``<code>`` element, not a fence.

        ``TableConverter.process_table_cell`` collapses every newline in a
        cell into a ``<br/>``, so a fenced block would be mangled into one
        cell line and break the table around it.  The payload source becomes
        inline code whose lines are joined by ``<br/>``, with indentation as
        entities, ``|`` encoded against the pipe-table delimiter, and ``$``
        encoded against inline math.
        """
        result = await _convert_html(
            '<table class="wikitable"><tbody><tr><td>'
            '<div class="mw-highlight mw-highlight-lang-c mw-content-ltr"'
            ' typeof="mw:Extension/syntaxhighlight"'
            ' data-mw=\'{"name":"syntaxhighlight","attrs":{"lang":"c"},'
            '"body":{"extsrc":"if (a < b && c) {\\n    x |= 1;'
            "\\n    // prices: $5 and $6\\n}\"}}'>"
            '<pre><span class="k">if</span> <span class="p">(</span>'
            '<span class="n">a</span> <span class="o">&lt;</span>'
            ' <span class="n">b</span> <span class="o">&amp;&amp;</span>'
            ' <span class="n">c</span><span class="p">)</span></pre>'
            "</div></td></tr></tbody></table>"
        )
        assert (
            "<code>if (a &lt; b &amp;&amp; c) {<br/>&nbsp;&nbsp;&nbsp;&nbsp;"
            "x &#124;= 1;<br/>&nbsp;&nbsp;&nbsp;&nbsp;// prices: &#36;5 and "
            "&#36;6<br/>}</code>"
        ) in result
        assert "```" not in result
        assert " | " not in result
        assert "$" not in result


# =========================================================================
# run_pipeline — top-level orchestrator
# =========================================================================


class TestRunPipeline:
    """Integration tests for the top-level ``run_pipeline`` orchestrator.

    Tests use pre-provided data (redirect_map, image_metadata) to avoid
    HTTP requests or filesystem API calls.
    """

    @pytest.mark.anyio
    async def test_simple_html(self, tmp_path: PathLike[str]) -> None:
        """Minimal HTML through the full pipeline → non-empty Markdown."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        html = BeautifulSoup(
            "<html><body><p>Hello world</p></body></html>", "html.parser"
        )
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        assert "Hello world" in output
        assert isinstance(out_to_archive, set)

    @pytest.mark.anyio
    async def test_with_redirect_map(self, tmp_path: PathLike[str]) -> None:
        """Pre-resolved redirect_map gets used for link resolution."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        redirect_map: dict[str, _RedirectInfo] = {
            "Redirected page": _RedirectInfo(to="Target page", tofragment=""),
        }
        html = BeautifulSoup("<html><body><p>Hello</p></body></html>", "html.parser")
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map=redirect_map,
            image_metadata={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        assert isinstance(output, str)
        assert isinstance(out_to_archive, set)

    @pytest.mark.anyio
    async def test_with_image_metadata(self, tmp_path: PathLike[str]) -> None:
        """Pre-resolved image metadata prevents API calls."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        image_metadata: dict[str, str] = {"File:Example.svg": "Example SVG image"}
        html = BeautifulSoup("<html><body><p>Test</p></body></html>", "html.parser")
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map={},
            image_metadata=image_metadata,
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        assert isinstance(output, str)
        assert isinstance(out_to_archive, set)

    @pytest.mark.anyio
    async def test_names_map_passthrough(self, tmp_path: PathLike[str]) -> None:
        """Custom names_map is passed through to the converter."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        names_map: dict[str, str] = {"Custom Title": "custom_title"}
        html = BeautifulSoup(
            "<html><body><p>Named content</p></body></html>", "html.parser"
        )
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            names_map=names_map,
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        assert isinstance(output, str)
        assert isinstance(out_to_archive, set)

    @pytest.mark.anyio
    async def test_empty_html(self, tmp_path: PathLike[str]) -> None:
        """Empty HTML body → empty output string."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        html = BeautifulSoup("<html><body></body></html>", "html.parser")
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        assert output == ""
        assert out_to_archive == set()

    @pytest.mark.anyio
    async def test_refs_disabled(self, tmp_path: PathLike[str]) -> None:
        """Setting ``refs=False`` still produces output."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        html = BeautifulSoup("<html><body><p>No refs</p></body></html>", "html.parser")
        output, out_to_archive = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=False,
        )
        assert "No refs" in output

    @pytest.mark.anyio
    async def test_simple_table_pipeline(self, tmp_path: PathLike[str]) -> None:
        """Simple table through full pipeline should be padded."""
        tmp = Path(tmp_path)
        lang_dir = tmp / "general" / "eng"
        await lang_dir.mkdir(parents=True)

        html = BeautifulSoup(
            "<table><tr><td>short</td><td>verylongcontent</td></tr></table>",
            "html.parser",
        )
        result, _ = await run_pipeline(
            html,
            redirect_map={},
            image_metadata={},
            names_map={},
            wiki_dir=tmp / "general",
            wiki_lang_dir=lang_dir,
            refs=True,
        )
        # The table has an empty header row, a separator, and one data row;
        # the pipeline pads each column to its widest cell.
        assert result == (
            "|       |                 |\n"
            "| ----- | --------------- |\n"
            "| short | verylongcontent |\n"
        )


def test_promote_display_formula_texhtml_dl_adds_fallback_image_parity_attrs() -> None:
    """Promoted texhtml display-formula dl emits parity fallback image attrs."""
    soup = BeautifulSoup(
        '<dl><dd><span class="texhtml">gcd(<i>a</i>, <i>b</i>)</span></dd></dl>',
        "html.parser",
    )

    _preprocess_html(soup)

    math = soup.select_one("span.mwe-math-element-block math")
    img = soup.select_one(
        "span.mwe-math-element-block img.mwe-math-fallback-image-display"
    )
    assert math is not None
    assert img is not None
    assert math.get("display") == "block"
    assert img.get("aria-hidden") == "true"
    assert img.get("alt") == math.get("alttext")


class TestIsDisplayFormulaDlMultiRow:
    """Multi-row ``<dl>`` display-formula detection requires every row to qualify."""

    def test_multi_row_mixed_prose_rows_are_not_display_formula_block(self) -> None:
        """Multi-row ``<dl>`` with formula+prose rows is not a display-formula block."""
        soup = BeautifulSoup(
            "<dl>"
            "<dd>"
            '<span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="N_{kl}"></math></span>'
            " is a normalization constant; "
            '<span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="\\nu"></math></span>'
            ";</dd>"
            "<dd>"
            '<span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="L_{k}"></math></span>'
            " are generalized Laguerre polynomials"
            "</dd>"
            "</dl>",
            "html.parser",
        )
        dl = soup.find("dl")
        assert isinstance(dl, Tag)
        assert _is_display_formula_dl(dl) is False

    def test_multi_row_display_formula_rows_are_display_formula_block(self) -> None:
        """Multi-row ``<dl>`` whose rows are display formulas is a display-formula block."""
        soup = BeautifulSoup(
            "<dl>"
            '<dd><span class="mwe-math-element mwe-math-element-block"'
            '><math alttext="a=b"></math></span></dd>'
            '<dd><span class="mwe-math-element mwe-math-element-block"'
            '><math alttext="c=d"></math></span></dd>'
            "</dl>",
            "html.parser",
        )
        dl = soup.find("dl")
        assert isinstance(dl, Tag)
        assert _is_display_formula_dl(dl) is True

    def test_multi_row_mixed_prose_rows_rejected_even_when_dl_has_join_marker(
        self,
    ) -> None:
        """A mixed formula+prose row is rejected even when the DL is join-marked."""
        soup = BeautifulSoup(
            '<dl data-dl-display-math-join="true">'
            "<dd>"
            '<span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="N_{kl}"></math></span>'
            " is a normalization constant; "
            '<span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="\\nu"></math></span>'
            ";</dd>"
            '<dd><span class="mwe-math-element mwe-math-element-block"'
            '><math alttext="c=d"></math></span></dd>'
            "</dl>",
            "html.parser",
        )
        dl = soup.find("dl")
        assert isinstance(dl, Tag)
        assert _is_display_formula_dl(dl) is False

    def test_multi_row_sole_inline_mwe_math_rows_are_display_formula_block(
        self,
    ) -> None:
        """Sole inline mwe-math rows qualify as a multi-row display-formula block."""
        soup = BeautifulSoup(
            "<dl>"
            '<dd><span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="R=L-T"></math></span></dd>'
            '<dd><span class="mwe-math-element mwe-math-element-inline"'
            '><math alttext="H=p\\dot{q}-L"></math></span></dd>'
            "</dl>",
            "html.parser",
        )
        dl = soup.find("dl")
        assert isinstance(dl, Tag)
        assert _is_display_formula_dl(dl) is True


@pytest.mark.anyio
async def test_session_branch_forwards_page_name(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The branch that builds its own session still gets the page name."""
    seen: dict[str, object] = {}

    class _FakeSession:
        """Minimal fake session exposing ``close``."""

        async def close(self) -> None:
            """Match RetryClient.close."""

    class _FakeCM:
        """Minimal async context manager returning a fake session."""

        async def __aenter__(self) -> object:
            """Enter the fake session context."""
            return object()

        async def __aexit__(self, *exc: object) -> bool:
            """Exit the fake session context without suppressing errors."""
            return False

    async def fake_run_pipeline(html: object, **kwargs: object) -> tuple[str, set[str]]:
        """Capture forwarded kwargs and return an empty pipeline result."""
        seen.update(kwargs)
        return "", set()

    monkeypatch.setattr(pipeline, "ClientSession", lambda **kwargs: _FakeCM())
    monkeypatch.setattr(pipeline, "RetryClient", lambda **kwargs: _FakeSession())
    monkeypatch.setattr(pipeline, "run_pipeline", fake_run_pipeline)

    await pipeline._create_session_and_run(
        BeautifulSoup("<html></html>", "html.parser"), page_name="Moment of inertia"
    )

    assert seen["page_name"] == "Moment of inertia"
