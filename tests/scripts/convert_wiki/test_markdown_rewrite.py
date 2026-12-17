"""Tests for scripts.convert_wiki.markdown_rewrite."""

import os
import re
from collections.abc import Mapping
from urllib.parse import unquote

import pytest

from scripts.convert_wiki import markdown_rewrite
from scripts.convert_wiki.config import _NAMES_MAP
from scripts.convert_wiki.markdown_rewrite import (
    _align_plain_to_raw,
    _build_link_index,
    _resolve_plain,
    _rewrite_article_heading,
    _rewrite_link_target,
    _rewrite_markdown_headings,
    _rewrite_markdown_links,
    _rewrite_plain_span,
)
from scripts.convert_wiki.stems import _UNUSABLE_STEMS, _stem_for_title
from scripts.convert_wiki.utils import _encode_stem, _fix_name_maybe, _fix_stem

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestFixNameMaybe:
    """Tests for the _fix_name_maybe function."""

    def test_normalize_non_breaking_space(self) -> None:
        """Should replace non-breaking spaces with regular spaces."""
        result = _fix_name_maybe("Hello\u00a0World")  # noqa: SLF001
        assert result == "Hello World"

    def test_mapped_name(self) -> None:
        """Should return the mapped name if it exists in _NAMES_MAP."""
        for key, expected in _NAMES_MAP.items():  # noqa: SLF001
            result = _fix_name_maybe(key)  # noqa: SLF001
            assert result == expected
            break
        else:
            assert isinstance(_fix_name_maybe("test"), str)  # noqa: SLF001

    def test_replace_underscores(self) -> None:
        """Should replace underscores with spaces when requested."""
        result = _fix_name_maybe(  # noqa: SLF001
            "Hello_World", replace_underscores=True
        )
        assert "_" not in result
        assert "Hello World" in result or result.islower()

    def test_single_char_name(self) -> None:
        """Should handle single character names without crashing."""
        result = _fix_name_maybe("A")  # noqa: SLF001
        assert isinstance(result, str)

    def test_short_name_lowercase_second_char(self) -> None:
        """Should lowercase first char when second char is already lowercase."""
        result = _fix_name_maybe("aBC")  # noqa: SLF001
        assert result == "aBC"

    def test_lowercase_first_char_relooks_up_names_map(self) -> None:
        """Lowercase-first-char fallback should consult names_map on lowered key."""
        names_map = {"lie bracket of vector fields": "Lie bracket of vector fields"}
        result = _fix_name_maybe(  # noqa: SLF001
            "Lie bracket of vector fields",
            names_map=names_map,
        )
        assert result == "Lie bracket of vector fields"

    def test_unmapped_title_still_lowercases_first_char(self) -> None:
        """Unmapped titles should keep the lowercase-first-char heuristic."""
        result = _fix_name_maybe("Fourier transform", names_map={})  # noqa: SLF001
        assert result == "fourier transform"


class TestResolvePlain:
    """Tests for _resolve_plain and the lookup layers it reads."""

    def test_name_map_hit(self) -> None:
        """Resolve an entry present in the name map."""
        names_map = {"modern physics": "Modern physics"}
        index = _build_link_index({}, names_map)
        assert (
            _resolve_plain("modern physics", index=index, replace_underscores=False)
            == "Modern physics"
        )

    def test_folded_match_recovers_a_lowercased_first_character(self) -> None:
        """The ingestion fallback damaged the first character only."""
        index = _build_link_index({}, {"Fourier transform": "Fourier transform"})
        assert (
            _resolve_plain("fourier transform", index=index, replace_underscores=False)
            == "Fourier transform"
        )

    def test_shouting_name_is_left_alone(self) -> None:
        """Case folding stops at the first character, so an all-caps name stays."""
        index = _build_link_index({}, {"Fourier transform": "Fourier transform"})
        assert (
            _resolve_plain("FOURIER transform", index=index, replace_underscores=False)
            == "FOURIER transform"
        )

    def test_replace_underscores_flag(self) -> None:
        """Underscore replacement when the flag is enabled."""
        names_map = {
            "legendre transformation on manifolds": "Legendre transformation on manifolds"
        }
        index = _build_link_index({}, names_map)
        assert (
            _resolve_plain(
                "legendre_transformation_on_manifolds",
                index=index,
                replace_underscores=True,
            )
            == "Legendre transformation on manifolds"
        )

    def test_unknown_text_is_unchanged(self) -> None:
        """A name the map does not hold is never guessed at.

        The lowercase-first-char fallback used to damage every title-case
        heading and fragment absent from the map.
        """
        index = _build_link_index({}, {"unrelated": "entry"})
        assert (
            _resolve_plain("Hubble's law", index=index, replace_underscores=False)
            == "Hubble's law"
        )

    def test_anchor_form_matches_a_colon_key(self) -> None:
        """The anchor form carries a colon-bearing key to its fragment."""
        names_map = {"A: b": "a: b"}
        index = _build_link_index({}, names_map)
        assert _resolve_plain("A b", index=index, replace_underscores=True) == "a: b"


class TestBuildLinkIndex:
    """Tests for _build_link_index."""

    def test_conflicting_anchor_stops_the_run(self) -> None:
        """Two keys that encode alike cannot be told apart, so building stops."""
        with pytest.raises(ValueError, match="anchor lookup"):
            _build_link_index({}, {"A: b": "x", "A b": "y"})

    def test_stem_layer_records_the_map_spelling(self) -> None:
        """The stem layer maps the base spelling to the effective one.

        The base stem is already lowercased by the ingestion fallback, so a
        stored link finds it through the folded layer rather than by exact
        spelling.
        """
        index = _build_link_index({}, {"A: b": "a: b"})
        assert index.stem_old["a_ b"] == "a_ b"
        assert index.stem_old_fold["a_ b"] == "a_ b"

    def test_real_name_map_indexes_without_collision(self) -> None:
        """The shipped name map, indexed against itself, is unambiguous."""
        index = _build_link_index(_NAMES_MAP, _NAMES_MAP)
        title, text = next(iter(_NAMES_MAP.items()))
        assert index.stem_old[_fix_stem(text)] == _fix_stem(text)

    def test_empty_base_map_collides_on_the_shipped_map(self) -> None:
        """A base map that does not describe the disk is refused, not guessed.

        With no base spelling, ``Brooks_Cole`` falls back to the heuristic,
        which claims the stem of ``Brooks Cole``; the two map to different
        stems, so the index cannot decide and stops.
        """
        with pytest.raises(ValueError, match="stem lookup"):
            _build_link_index({}, _NAMES_MAP)

    @pytest.mark.parametrize("unusable", sorted(_UNUSABLE_STEMS))
    def test_a_value_stem_is_rejected_by_the_stem_authority(
        self, unusable: str
    ) -> None:
        """The rejection reads as the stem authority's, not a local copy.

        ``_UNUSABLE_STEMS`` names no linkable file, so the map value is
        refused.  The wording is ``stems._stem_for_title``'s, which is the
        one place that decides a stem is unusable.
        """
        with pytest.raises(ValueError) as excinfo:
            _build_link_index({}, {"safe title": unusable})
        with pytest.raises(ValueError) as expected:
            _stem_for_title("safe title", {"safe title": unusable})
        assert str(excinfo.value) == str(expected.value)

    def test_the_link_encoder_is_the_one_definition(self) -> None:
        """This module writes links with ``utils._encode_stem`` itself."""
        assert markdown_rewrite._encode_stem is _encode_stem  # noqa: SLF001

    def test_both_stems_come_from_the_stem_authority(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """The base and effective stems are one resolver's answers.

        The effective map is the one passed, so a value is read back as the
        map spells it; resolving the value against an empty map instead would
        run the lowercase-first-character fallback over it.
        """
        calls: list[tuple[str, Mapping[str, str] | None]] = []

        def spy(title: str, names_map: Mapping[str, str] | None = None) -> str:
            """Record calls and delegate to the real stem resolver."""
            calls.append((title, names_map))
            return _stem_for_title(title, names_map)

        monkeypatch.setattr(markdown_rewrite, "_stem_for_title", spy)
        _build_link_index({}, {"safe title": "Target"})
        assert calls == [("safe title", {}), ("safe title", {"safe title": "Target"})]


class TestRewritePlainSpan:
    """Tests for _rewrite_plain_span and_align_plain_to_raw."""

    def test_markup_free_fast_path(self) -> None:
        """Plain text with no markup returns the new string directly."""
        assert _rewrite_plain_span(
            "Modern physics", "Modern physics", "Modern physics"
        ) == ("Modern physics")

    def test_plain_equals_raw_returns_new(self) -> None:
        """When plain equals raw, return the rewritten string."""
        assert _rewrite_plain_span(
            "modern physics", "modern physics", "Modern physics"
        ) == ("Modern physics")

    def test_emphasis_stripped_raw(self) -> None:
        """Markup-stripped plain differs from raw; alignment is used."""
        raw = "modern _physics_"
        assert _rewrite_plain_span(raw, "modern physics", "Modern physics") == (
            "Modern _physics_"
        )

    def test_escaped_parens_raw(self) -> None:
        """Escaped parentheses in raw text are preserved."""
        raw = r"Phase space coordinates \(_p_, _q_\) and Hamiltonian _H_"
        plain = "Phase space coordinates (p, q) and Hamiltonian H"
        new = "phase space coordinates (p, q) and Hamiltonian H"
        assert _rewrite_plain_span(raw, plain, new) == (
            r"phase space coordinates \(_p_, _q_\) and Hamiltonian _H_"
        )

    def test_markup_after_plain(self) -> None:
        """Markup trailing the plain span is preserved."""
        raw = "modern physics _and more_"
        assert _rewrite_plain_span(
            raw, "modern physics and more", "Modern physics and more"
        ) == ("Modern physics _and more_")

    def test_insert_spanning_markup(self) -> None:
        """Inserted text spans across existing markup."""
        raw = "modern _physics_"
        assert _rewrite_plain_span(raw, "modern physics", "modern applied physics") == (
            "modern applied _physics_"
        )

    def test_alignment_failure_returns_raw(self) -> None:
        """Alignment failure returns the original raw string."""
        assert _rewrite_plain_span("abc", "xyz", "xyz") == "abc"

    def test_align_helper_subsequence(self) -> None:
        """Subsequence alignment maps plain chars to raw indices."""
        assert _align_plain_to_raw("a_b_c", "abc") == [0, 2, 4]


class TestRewriteMarkdownLinks:
    """Tests for _rewrite_markdown_links."""

    def test_rewrite_link_target(self) -> None:
        """Should rewrite encoded markdown link targets."""
        text = "See [physics](modern%20physics.md) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {"modern physics": "Modern physics"},
        )
        assert rewritten == "See [physics](Modern%20physics.md) for details."

    def test_fragment_only_target_left_alone(self) -> None:
        """A target with no page part has no stem to rewrite."""
        text = "See [third law](#third%20law.md) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {"modern physics": "Modern physics"},
        )
        assert rewritten == text

    def test_fragment_only_target_rewritten_via_names_map(self) -> None:
        """A same-page fragment is re-cased through the name map."""
        text = "see [details](#Features%20section) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {},
            names_map={"Features section": "features section"},
        )
        assert rewritten == "see [details](#features%20section) for details."

    def test_fragment_only_target_leaves_display_text_alone(self) -> None:
        """The escaped # in the link text is display text and survives."""
        text = "see [\\#Features section](#Features%20section) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {},
            names_map={"Features section": "features section"},
        )
        assert (
            rewritten == "see [\\#Features section](#features%20section) for details."
        )

    def test_fragment_only_target_no_match_unchanged(self) -> None:
        """A fragment the name map does not know survives untouched."""
        text = "See [Section](#Section%20Name) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {},
            names_map={"unrelated": "entry"},
        )
        assert rewritten == text

    def test_footnote_anchor_unchanged(self) -> None:
        """Reference anchors like #^ref-13 flow through and survive."""
        text = "A claim[\\[1\\]](#^ref-13) stays."
        rewritten = _rewrite_markdown_links(
            text,
            {},
            names_map={"unrelated": "entry"},
        )
        assert rewritten == text

    def test_rewrite_link_target_fragment_only(self) -> None:
        """Direct call: a fragment-only target re-cases through the map."""
        result = _rewrite_link_target(
            "#Third%20law",
            {},
            names_map={"Third law": "third law"},
        )
        assert result == "#third%20law"

    def test_md_infix_target_not_rewritable(self) -> None:
        """A destination merely containing '.md' names no page and is skipped.

        The loose ``'.md' in url`` filter used to admit names like
        ``notes.md.txt``, and the stem decoder raised on them.
        """
        text = "See [notes](notes.md.txt)."
        rewritten = _rewrite_markdown_links(
            text,
            {"notes.md.txt": "Notes.md.txt"},
        )
        assert rewritten == text

    def test_bare_hash_target_preserved(self) -> None:
        """An empty fragment anchor survives as written."""
        text = "See [top](#)."
        rewritten = _rewrite_markdown_links(
            text,
            {},
            names_map={"unrelated": "entry"},
        )
        assert rewritten == text

    def test_md_suffix_after_fragment_is_moved_back(self) -> None:
        """The older ``Page#anchor.md`` shape is read as a page link."""
        text = "See [inverse](proportionality%20(mathematics)#inverse%20proportionality.md)."
        rewritten = _rewrite_markdown_links(text, {"modern physics": "Modern physics"})
        assert rewritten == (
            "See [inverse](proportionality%20(mathematics).md#inverse%20proportionality)."
        )

    def test_rewrite_preserves_fragment(self) -> None:
        """Fragments should survive link rewrites."""
        text = "See [physics](modern%20physics.md#section)."
        rewritten = _rewrite_markdown_links(
            text,
            {"modern physics": "Modern physics"},
        )
        assert rewritten == "See [physics](Modern%20physics.md#section)."

    def test_rewrite_preserves_flashcard_markup(self) -> None:
        """Flashcard wrappers should remain intact while links inside change."""
        text = "{@{See [physics](modern%20physics.md)}@}"
        rewritten = _rewrite_markdown_links(
            text,
            {"modern physics": "Modern physics"},
        )
        assert rewritten == "{@{See [physics](Modern%20physics.md)}@}"

    def test_rewrite_parenthetical_stem(self) -> None:
        """Parentheses in .md link targets must not truncate rewriting."""
        text = "See [exp](Exponential%20map%20(Lie%20group).md)."
        rewritten = _rewrite_markdown_links(
            text,
            {"Exponential map (Lie group)": "exponential map (Lie group)"},
        )
        assert rewritten == "See [exp](exponential%20map%20(Lie%20group).md)."

    def test_rewrite_parenthetical_with_fragment(self) -> None:
        """Fragments on parenthetical stems should survive rewriting."""
        text = "See [x](foo%20(bar).md#sec)."
        rewritten = _rewrite_markdown_links(
            text,
            {"foo (bar)": "Foo (bar)"},
        )
        assert rewritten == "See [x](Foo%20(bar).md#sec)."

    def test_rewrite_multiple_links_one_parenthetical(self) -> None:
        """Only matching parenthetical links should migrate."""
        text = "[a](Exponential%20map%20(Lie%20group).md) [b](modern%20physics.md)"
        rewritten = _rewrite_markdown_links(
            text,
            {
                "Exponential map (Lie group)": "exponential map (Lie group)",
                "modern physics": "Modern physics",
            },
        )
        assert (
            rewritten == "[a](exponential%20map%20(Lie%20group).md) "
            "[b](Modern%20physics.md)"
        )

    def test_rewrite_preserves_flashcard_with_parenthetical(self) -> None:
        """Flashcard wrappers with parenthetical links should rewrite targets."""
        text = "{@{See [exp](Exponential%20map%20(Lie%20group).md)}@}"
        rewritten = _rewrite_markdown_links(
            text,
            {"Exponential map (Lie group)": "exponential map (Lie group)"},
        )
        assert rewritten == "{@{See [exp](exponential%20map%20(Lie%20group).md)}@}"

    def test_rewrite_skips_non_md_links(self) -> None:
        """Non-markdown URLs should be left unchanged."""
        text = "See [site](https://example.com) for details."
        rewritten = _rewrite_markdown_links(
            text,
            {"example": "Example"},
        )
        assert rewritten == text

    def test_rewrite_links_with_apostrophe(self) -> None:
        """Apostrophe links should be rewritten despite mistune %27 encoding."""
        text = "[d'Alembert](Jean%20le%20Rond%20d'Alembert.md)"
        rewritten = _rewrite_markdown_links(
            text,
            {"Jean le Rond d'Alembert": "Jean Le Rond d'Alembert"},
        )
        assert rewritten == "[d'Alembert](Jean%20Le%20Rond%20d'Alembert.md)"

    def test_rewrite_links_apostrophe_no_migration_no_change(self) -> None:
        """Apostrophe links without a matching migration stay byte-identical."""
        text = "[d'Alembert](Jean%20Le%20Rond%20d'Alembert.md)"
        rewritten = _rewrite_markdown_links(
            text,
            {"modern physics": "Modern physics"},
        )
        assert rewritten == text

    def test_rewrite_links_apostrophe_fragment(self) -> None:
        """Fragments on apostrophe links should round-trip."""
        text = "[d'Alembert](Jean%20le%20Rond%20d'Alembert.md#biography)"
        rewritten = _rewrite_markdown_links(
            text,
            {"Jean le Rond d'Alembert": "Jean Le Rond d'Alembert"},
        )
        assert rewritten == "[d'Alembert](Jean%20Le%20Rond%20d'Alembert.md#biography)"


class TestRewriteLinkFragments:
    """Tests for fragment (anchor) rewriting via the name map."""

    def test_rewrites_fragment_casing(self) -> None:
        """A mis-cased fragment should be corrected through the name map."""
        text = "[x](Legendre%20transformation.md#legendre%20transformation%20on%20manifolds)"
        names_map = {
            "legendre transformation on manifolds": "Legendre transformation on manifolds"
        }
        rewritten = _rewrite_markdown_links(text, {}, names_map=names_map)
        assert rewritten == (
            "[x](Legendre%20transformation.md#Legendre%20transformation%20on%20manifolds)"
        )

    def test_fragment_only_run_no_stem_change(self) -> None:
        """With no migrations, the stem should also be corrected via
        names_map when the stem maps to a different canonical value.
        This is the primary fix for the bug where links with wrong-stem
        casing were never corrected when the mapping already existed
        in the base name_map (so no migration was generated)."""
        text = "[x](modern%20physics.md#modern%20physics)"
        names_map = {"modern physics": "Modern physics"}
        rewritten = _rewrite_markdown_links(text, {}, names_map=names_map)
        assert rewritten == "[x](Modern%20physics.md#Modern%20physics)"

    def test_fragment_follows_the_map_case(self) -> None:
        """A fragment is re-cased to the map's spelling, and stays there.

        The stem is already canonical, so only the anchor changes; a second
        run must leave the result byte-identical.
        """
        text = "[x](Schwarz's%20theorem.md#schwarz's%20theorem)"
        names_map = {"Schwarz's theorem": "Schwarz's theorem"}
        rewritten = _rewrite_markdown_links(text, {}, names_map=names_map)
        assert rewritten == "[x](Schwarz's%20theorem.md#Schwarz's%20theorem)"
        assert _rewrite_markdown_links(rewritten, {}, names_map=names_map) == rewritten

    def test_fragment_and_stem_rewrite(self) -> None:
        """Both stem migration and fragment re-casing apply together."""
        text = "[x](modern%20physics.md#modern%20physics)"
        names_map = {"modern physics": "Modern physics"}
        migrations = {"modern physics": "Modern physics"}
        rewritten = _rewrite_markdown_links(text, migrations, names_map=names_map)
        assert rewritten == "[x](Modern%20physics.md#Modern%20physics)"

    def test_stem_corrected_via_names_map_fallback(self) -> None:
        """When no migration exists (mapping already in base name_map),
        the names_map fallback should still correct link stems with
        wrong casing. This is the regression test for the bug where
        links like ``einstein%20ring.md`` were never corrected because
        the mapping already existed in the base name_map, so no stem
        migration was generated."""
        text = "See [ring](einstein%20ring.md) or [rings](einstein%20rings.md)."
        names_map = {
            "einstein ring": "Einstein ring",
            "einstein rings": "Einstein rings",
        }
        # Empty migrations — simulates the case where the mapping
        # already existed in the base name_map.
        rewritten = _rewrite_markdown_links(text, {}, names_map=names_map)
        assert (
            rewritten
            == "See [ring](Einstein%20ring.md) or [rings](Einstein%20rings.md)."
        )

    def test_stem_unchanged_when_absent_from_names_map(self) -> None:
        """A stem not present in names_map should not be rewritten."""
        text = "[x](modern%20physics.md)"
        names_map = {"Fourier transform": "Fourier transform"}
        rewritten = _rewrite_markdown_links(text, {}, names_map=names_map)
        assert rewritten == text


class TestRewriteArticleHeading:
    """Tests for _rewrite_article_heading."""

    def test_rewrites_first_heading(self) -> None:
        """Should replace the first markdown heading."""
        text = "# modern physics\n\nBody."
        rewritten = _rewrite_article_heading(text, "Modern physics")
        assert rewritten.startswith("# Modern physics\n")

    def test_preserves_frontmatter(self) -> None:
        """YAML frontmatter should be preserved."""
        text = "---\naliases:\n  - modern physics\n---\n\n# modern physics\n"
        rewritten = _rewrite_article_heading(text, "Modern physics")
        assert (
            "---\naliases:\n  - modern physics\n---\n\n# Modern physics\n" == rewritten
        )


"""Effective name map after the test mapping merges over the base map."""
_EFFECTIVE = {
    "Modern physics": "Modern physics",
    "modern physics": "Modern physics",
    "Fourier transform": "Fourier transform",
    "fourier transform": "Fourier transform",
}
"""Stem migrations implied by the effective name map."""
_MIGRATIONS = {"modern physics": "Modern physics"}


class TestRewriteMarkdownHeadings:
    """Tests for _rewrite_markdown_headings."""

    def test_rewrites_all_heading_levels(self) -> None:
        """Should re-case headings at every level ``#``-``######``."""
        text = "".join(f"{'#' * level} modern physics\n" for level in range(1, 7))
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "".join(
            f"{'#' * level} Modern physics\n" for level in range(1, 7)
        )

    def test_map_alone_recases_a_lowercase_variant(self) -> None:
        """A lowercase variant follows the map without a stem migration."""
        text = "## modern physics\n"
        assert _rewrite_markdown_headings(text, _EFFECTIVE) == "## Modern physics\n"

    def test_proper_noun_heading_is_not_lowercased(self) -> None:
        """A heading the map does not hold keeps its case."""
        text = "### Hubble's law and the expansion of the universe\n"
        assert _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS) == text

    def test_proper_noun_in_a_mapped_heading_is_adopted(self) -> None:
        """A heading the map holds is still re-cased."""
        text = "## hubble law\n"
        assert _rewrite_markdown_headings(text, {"hubble law": "Hubble law"}) == (
            "## Hubble law\n"
        )

    def test_preserves_frontmatter_including_comments(self) -> None:
        """YAML frontmatter (even ``# comment`` lines) must stay untouched."""
        text = (
            "---\naliases:\n  - modern physics\n# comment\n---\n\n## modern physics\n"
        )
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == (
            "---\naliases:\n  - modern physics\n# comment\n---\n\n## Modern physics\n"
        )

    def test_skips_fenced_code_blocks(self) -> None:
        """``#``-lines inside fenced code must not be rewritten or steal tokens."""
        text = "```python\n# modern physics\nprint('x')\n```\n\n## modern physics\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert (
            rewritten
            == "```python\n# modern physics\nprint('x')\n```\n\n## Modern physics\n"
        )

    def test_preserves_trailing_hashes(self) -> None:
        """Trailing closing ``#``s and leading markers must be kept."""
        text = "## modern physics ###\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "## Modern physics ###\n"

    def test_rewrites_duplicate_heading_text(self) -> None:
        """Every occurrence of the same heading text should be rewritten."""
        text = "## modern physics\n\nBody.\n\n### modern physics\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "## Modern physics\n\nBody.\n\n### Modern physics\n"

    def test_idempotent_on_canonical_headings(self) -> None:
        """Canonical headings under the effective map must not change."""
        text = "## Modern physics\n\n### Fourier transform\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == text

    def test_rewrites_whole_link_heading(self) -> None:
        """A heading that is entirely a link rewrites its text, not the target."""
        text = "## [modern physics](modern%20physics.md)\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "## [Modern physics](modern%20physics.md)\n"

    def test_skips_partially_marked_heading(self) -> None:
        """Mixed markup headings are left untouched (plain text not contiguous)."""
        text = "## [modern physics](modern%20physics.md) notes\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == text

    def test_skips_setext_and_nested_headings(self) -> None:
        """Setext, blockquote, and list headings are out of scope."""
        text = "modern physics\n---\n\n> ## modern physics\n\n- item\n  ## modern physics\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == text

    def test_unchanged_for_empty_or_headingless_input(self) -> None:
        """Empty and heading-less text must round-trip unchanged."""
        assert _rewrite_markdown_headings("", _EFFECTIVE, _MIGRATIONS) == ""
        text = "Just prose.\n"
        assert _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS) == text

    def test_preserves_line_endings(self) -> None:
        """Original line endings (CRLF) must survive rewriting."""
        text = "## modern physics\r\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "## Modern physics\r\n"

    def test_empty_names_map_returns_unchanged(self) -> None:
        """An empty names map must not rewrite anything."""
        text = "## modern physics\n"
        assert _rewrite_markdown_headings(text, {}) == text

    def test_rewrites_heading_with_inline_markup(self) -> None:
        """Escaped parens and emphasis markup must be preserved while the
        plain-text projection is rewritten (the special-header case)."""
        text = "### Phase space coordinates \\(_p_, _q_\\) and Hamiltonian _H_\n"
        names_map = {
            "Phase space coordinates (p, q) and Hamiltonian H": (
                "phase space coordinates (p, q) and Hamiltonian H"
            )
        }
        rewritten = _rewrite_markdown_headings(text, names_map)
        assert rewritten == (
            "### phase space coordinates \\(_p_, _q_\\) and Hamiltonian _H_\n"
        )

    def test_rewrites_emphasis_only_heading(self) -> None:
        """A heading whose plain text is wrapped in emphasis keeps the markup."""
        text = "## _modern physics_\n"
        rewritten = _rewrite_markdown_headings(text, _EFFECTIVE, _MIGRATIONS)
        assert rewritten == "## _Modern physics_\n"

    def test_rewrites_markup_after_plain_heading(self) -> None:
        """Markup trailing the plain text is preserved on rewrite."""
        text = "## modern physics _and more_\n"
        names_map = {"modern physics and more": "Modern physics and more"}
        rewritten = _rewrite_markdown_headings(text, names_map)
        assert rewritten == "## Modern physics _and more_\n"


class TestRewriteLinkTargetLegacyFragments:
    """Tests for ``_rewrite_link_target`` with legacy dot-escaped fragments."""

    def test_legacy_fragment_decoded_and_cased(self) -> None:
        """Legacy escape should be decoded and name-map cased on read-back."""
        target = (
            "Segal%E2%80%93Bargmann%20space.md#The%20Segal.E2.80.93Bargmann%20transform"
        )
        names_map = {
            "Segal\u2013Bargmann space": "segal\u2013bargmann space",
            "The Segal\u2013Bargmann transform": "the Segal\u2013Bargmann transform",
        }
        result = _rewrite_link_target(target, {}, names_map=names_map)
        assert ".E2" not in result
        assert "#the%20Segal\u2013Bargmann%20transform" in result

    def test_percent_only_fragments_unchanged(self) -> None:
        """A fragment with no legacy escapes must stay the same."""
        target = "page.md#Section%20Name"
        result = _rewrite_link_target(target, {}, names_map={})
        assert result == target

    def test_idempotent_for_decoded_fragment(self) -> None:
        """Applying _rewrite_link_target twice must produce the same output."""
        target = (
            "segal%E2%80%93bargmann%20space.md#the%20Segal%E2%80%93Bargmann%20transform"
        )
        names_map = {
            "Segal\u2013Bargmann space": "segal\u2013bargmann space",
            "The Segal\u2013Bargmann transform": "the Segal\u2013Bargmann transform",
        }
        first = _rewrite_link_target(target, {}, names_map=names_map)
        second = _rewrite_link_target(first, {}, names_map=names_map)
        assert first == second


class TestLosslessRewrite:
    """A rewrite may repoint a link; it may never re-spell one it did not."""

    def test_a_legal_unresolved_stem_keeps_its_trailing_dot(self) -> None:
        """A dotted abbreviation stays dotted."""
        text = "see [iid](i.i.d..md) and [iid](i.i.d..md#definition)"
        assert _rewrite_markdown_links(text, {}, names_map={}) == text

    def test_a_legal_unresolved_stem_keeps_its_trailing_space(self) -> None:
        """A name that ends in a space before `.md` stays as written."""
        text = "[x](Notjustmoreidlechatter%20.md)"
        assert _rewrite_markdown_links(text, {}, names_map={}) == text

    def test_an_impossible_stem_is_left_alone_by_default(self) -> None:
        """The rewrite never sanitises a name it did not resolve."""
        text = "[a](C*-algebra.md) [b](Template:Cite%20journal.md)"
        assert _rewrite_markdown_links(text, {}, names_map={}) == text

    def test_an_unresolved_stem_is_not_re_sanitised(self) -> None:
        """A legal destination with a comma and dot is not re-spelled."""
        text = "[x](Washington,%20D.C..md)"
        assert _rewrite_markdown_links(text, {}, names_map={"zzz": "y"}) == text


class TestRewriteNeverBreaksAWorkingLink:
    """A rewrite may repoint a link; it may never orphan one."""

    _LINK = re.compile(r"\]\(([^)\s]+\.md)(?:#[^)]*)?\)")

    def test_no_working_link_is_orphaned(self) -> None:
        """A destination that resolves today still resolves after the rewrite."""
        index = _build_link_index(_NAMES_MAP, _NAMES_MAP)
        orphaned: list[str] = []
        checked = 0
        for root, _dirs, names in os.walk("general"):
            for name in names:
                if not name.endswith(".md"):
                    continue
                path = os.path.join(root, name)
                if os.path.islink(path):
                    continue
                with open(path, encoding="utf-8") as handle:
                    text = handle.read()
                directory = os.path.dirname(path)
                for destination in {
                    unquote(match[1]) for match in self._LINK.finditer(text)
                }:
                    if not os.path.lexists(os.path.join(directory, destination)):
                        continue
                    checked += 1
                    rewritten = unquote(
                        _rewrite_link_target(
                            destination,
                            {},
                            names_map=_NAMES_MAP,
                            index=index,
                        )
                    )
                    if rewritten == destination:
                        continue
                    if not os.path.lexists(os.path.join(directory, rewritten)):
                        orphaned.append(f"{path}: {destination} -> {rewritten}")
        assert checked > 0
        assert orphaned == []


class TestRepairIllegalNames:
    """The repair writes what the converter would have written."""

    def test_repair_mode_sanitises_an_article_title(self) -> None:
        """A title loses the character Windows forbids."""
        text = "[a](C*-algebra.md) [b](Why%20Socialism%3F.md)"
        repaired = _rewrite_markdown_links(text, {}, names_map={}, repair_illegal=True)
        assert repaired == "[a](C%5F-algebra.md) [b](Why%20Socialism%5F.md)"

    def test_repair_mode_turns_a_namespace_link_into_its_url(self) -> None:
        """A preserved namespace becomes its Wikipedia URL."""
        text = "[dubious](Wikipedia:Accuracy%20dispute.md#disputed%20statement)"
        repaired = _rewrite_markdown_links(text, {}, names_map={}, repair_illegal=True)
        assert repaired == (
            "[dubious](https://en.wikipedia.org/wiki/Wikipedia:Accuracy%20dispute"
            "#disputed%20statement)"
        )

    def test_repair_mode_turns_a_wiktionary_link_into_its_url(self) -> None:
        """An interwiki link becomes its Wiktionary URL."""
        repaired = _rewrite_markdown_links(
            "[nimm](wikt:nimm.md)", {}, names_map={}, repair_illegal=True
        )
        assert repaired == "[nimm](https://en.wiktionary.org/wiki/nimm)"

    def test_repair_mode_points_a_language_link_at_its_language_dir(self) -> None:
        """A language interwiki points at the language directory."""
        repaired = _rewrite_markdown_links(
            "[x](de:Tom%20Leinster.md)", {}, names_map={}, repair_illegal=True
        )
        assert repaired == "[x](../deu/Tom%20Leinster.md)"

    def test_repair_mode_leaves_a_legal_stem_alone(self) -> None:
        """A legal stem is untouched by the repair."""
        text = "[a](i.i.d..md) [b](Q.E.D..md) [c](Notjustmoreidlechatter%20.md)"
        assert (
            _rewrite_markdown_links(text, {}, names_map={}, repair_illegal=True) == text
        )

    def test_repair_mode_leaves_a_commented_link_alone(self) -> None:
        """A commented destination is out of the repair's reach."""
        text = "<!-- [portal](Portal:Business.md) -->"
        assert (
            _rewrite_markdown_links(text, {}, names_map={}, repair_illegal=True) == text
        )

    def test_repair_mode_keeps_a_relative_path_it_can_write(self) -> None:
        """A relative path with a legal name is untouched."""
        text = "see [a](../fra/Charles%20Bioche.md), [b](./photon%20energy.md)"
        assert (
            _rewrite_markdown_links(text, {}, names_map={}, repair_illegal=True) == text
        )

    def test_repair_mode_sanitises_only_the_last_component_of_a_path(self) -> None:
        """A path keeps its directories and fixes its name."""
        repaired = _rewrite_markdown_links(
            "[a](../eng/C*-algebra.md)", {}, names_map={}, repair_illegal=True
        )
        assert repaired == "[a](../eng/C%5F-algebra.md)"

    def test_repair_mode_is_off_by_default(self) -> None:
        """The repair runs only when asked."""
        text = "[a](C*-algebra.md)"
        assert _rewrite_markdown_links(text, {}, names_map={}) == text
