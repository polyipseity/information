"""Tests for scripts.convert_wiki.stems."""

import pytest

from scripts.convert_wiki import config as _cfg
from scripts.convert_wiki.stems import _stem_for_title
from scripts.convert_wiki.utils import _encode_stem, _fix_stem

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestUnrepresentableStem:
    """A title whose stem names nothing stops the run."""

    @pytest.mark.parametrize("title", ["", " ", "\u00a0", ".", ".."])
    def test_a_title_with_no_usable_stem_raises(self, title: str) -> None:
        """A title that cannot name anything is refused."""
        with pytest.raises(ValueError, match="produced stem.*which is unusable"):
            _stem_for_title(title, {})

    def test_a_trailing_period_is_kept(self) -> None:
        """A trailing period is kept, so the filename becomes ``name..md``."""
        assert _stem_for_title("Liboff, Richard L.", {}) == "Liboff, Richard L."
        assert (
            f"{_stem_for_title('Liboff, Richard L.', {})}.md" == "Liboff, Richard L..md"
        )

    def test_a_dotted_abbreviation_keeps_its_dots(self) -> None:
        """Dots in an abbreviation are preserved, including a trailing one."""
        assert _stem_for_title("Q.E.D.", {}) == "Q.E.D."
        assert _stem_for_title("I.i.d.", {"I.i.d.": "i.i.d."}) == "i.i.d."
        assert _stem_for_title("U.S.", {}) == "U.S."
        assert _stem_for_title("Ph.D.", {}) == "Ph.D."


class TestStemForTitle:
    """Tests for _stem_for_title."""

    def test_uses_name_map(self) -> None:
        """Mapped titles should resolve to the configured stem."""
        names_map = {"Modern physics": "Modern physics"}
        assert _stem_for_title("Modern physics", names_map) == "Modern physics"

    def test_matches_legacy_target_filename_behavior(self) -> None:
        """Should match the old reconcile _target_filename heuristic."""
        title = next(iter(_cfg._NAMES_MAP))
        assert _stem_for_title(title) == _stem_for_title(title, _cfg._NAMES_MAP)

    def test_mapped_value_differs_from_title(self) -> None:
        """A map value that differs from the title becomes the stem."""
        assert _stem_for_title("A: b", {"A: b": "x y"}) == "x y"

    def test_nbsp_map_key_pitfall(self) -> None:
        """A map key carrying nbsp can never match: lookup titles normalise nbsp to space first."""
        names_map = {"A\u00a0B": "x"}
        # Both spellings normalise to "A B", which is not a key in the map.
        assert _stem_for_title("A B", names_map) == "A B"
        assert _stem_for_title("A\u00a0B", names_map) == "A B"


class TestFixStem:
    """A stem is sanitised knowing that ``.md`` follows it."""

    def test_trailing_dot_survives_because_the_name_ends_in_md(self) -> None:
        """A dotted abbreviation keeps its final dot."""
        assert _fix_stem("i.i.d.") == "i.i.d."

    def test_trailing_space_survives_for_the_same_reason(self) -> None:
        """A trailing space before `.md` is legal and survives."""
        assert _fix_stem("Notjustmoreidlechatter ") == "Notjustmoreidlechatter "

    def test_dotted_initials_and_citations_survive(self) -> None:
        """Dotted initials survive a sanitised stem."""
        assert _fix_stem("Taylor, F. W.") == "Taylor, F. W."
        assert _fix_stem("Q.E.D.") == "Q.E.D."
        assert _fix_stem("0.999...") == "0.999..."

    def test_illegal_characters_are_still_replaced(self) -> None:
        """A name Windows forbids still becomes a legal one."""
        assert _fix_stem("Template:Cite journal") == "Template_Cite journal"
        assert _fix_stem("C*-algebra") == "C_-algebra"
        assert _fix_stem("Why Socialism?") == "Why Socialism_"
        assert _fix_stem("A: b") == "A_ b"

    def test_a_device_name_is_still_suffixed(self) -> None:
        """A device name is suffixed, never truncated."""
        assert _fix_stem("con") == "con_"
        assert _fix_stem("NUL") == "NUL_"

    def test_a_long_stem_keeps_the_extension_it_will_carry(self) -> None:
        """A long stem loses characters, never its extension."""
        stem = _fix_stem("x" * 300)
        assert len(stem) == 252
        assert _fix_stem(stem) == stem

    def test_an_empty_result_is_empty(self) -> None:
        """An empty stem stays empty."""
        assert _fix_stem("") == ""
        assert _fix_stem(" ") == ""


class TestEncodeStem:
    """A stem reaching a link target is sanitised, then percent-encoded."""

    def test_a_space_becomes_its_percent_escape(self) -> None:
        """A destination cannot carry a literal space."""
        assert _encode_stem("Modern physics") == "Modern%20physics"

    def test_an_underscore_becomes_its_percent_escape(self) -> None:
        """An underscore in a destination is escaped, not left literal."""
        assert _encode_stem("C*-algebra") == "C%5F-algebra"

    def test_a_character_windows_forbids_is_sanitised_first(self) -> None:
        """The sanitiser runs before the escape, so its ``_`` is escaped too."""
        assert _encode_stem("A: b") == "A%5F%20b"
