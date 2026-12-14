"""Tests for scripts.convert_wiki.stems."""

import pytest

from scripts.convert_wiki.stems import _stem_for_title

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestUnrepresentableStem:
    """A title whose stem names nothing stops the run."""

    @pytest.mark.parametrize("title", ["", " ", "\u00a0", ".", ".."])
    def test_a_title_with_no_usable_stem_raises(self, title: str) -> None:
        """A title that cannot name anything is refused."""
        with pytest.raises(ValueError, match="no usable filename stem"):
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
