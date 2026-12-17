"""Tests for scripts/convert_wiki/utils.py.

These tests cover the pure helper functions used throughout the package.
"""

import inspect
import os
import re
from os import PathLike

import pytest
from anyio import Path as AnyioPath
from bs4 import BeautifulSoup, Tag

from scripts.convert_wiki import utils as _mod
from scripts.convert_wiki.utils import _encode_stem, _fix_stem

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestFindChildExact:
    """Tests for exact basename lookup."""

    @pytest.mark.anyio
    async def test_distinguishes_case(self, tmp_path: PathLike[str]) -> None:
        """Wrong casing must not match canonical basename."""
        parent = AnyioPath(tmp_path)
        await (parent / "Exponential map.md").write_text("x", encoding="UTF-8")

        assert await _mod._find_child_exact(parent, "Exponential map.md") is not None  # noqa: SLF001
        assert await _mod._find_child_exact(parent, "exponential map.md") is None  # noqa: SLF001

    @pytest.mark.anyio
    async def test_ignores_case_insensitive_exists(
        self,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Exact lookup must not treat kernel exists() as a casing match."""
        parent = AnyioPath(tmp_path)
        on_disk = parent / "Exponential map.md"
        await on_disk.write_text("x", encoding="UTF-8")

        original_exists = AnyioPath.exists

        async def fake_exists(self: AnyioPath) -> bool:
            """Return True for case-insensitive matches of ``exponential map.md``."""
            if self.name.lower() == "exponential map.md":
                return True
            return await original_exists(self)

        monkeypatch.setattr(AnyioPath, "exists", fake_exists)

        assert await _mod._find_child_exact(parent, "exponential map.md") is None  # noqa: SLF001


class TestFoldedCaseChildHelpers:
    """Case-insensitive helpers match by _fold_text, not str.lower."""

    @pytest.mark.parametrize(
        ("stored", "requested"),
        [
            ("Straße.md", "STRASSE.md"),
            ("Cafe\u0301.md", "CAF\u00c9.md"),
        ],
    )
    @pytest.mark.anyio
    async def test_find_child_matches_folded_spelling(
        self, tmp_path: PathLike[str], stored: str, requested: str
    ) -> None:
        """A spelling only _fold_text equates is found."""
        parent = AnyioPath(tmp_path)
        child = parent / stored
        await child.write_text("x", encoding="UTF-8")

        found = await _mod._find_child_case_insensitive(parent, requested)  # noqa: SLF001

        assert found is not None
        assert found.name == stored

    @pytest.mark.parametrize(
        ("stored", "requested"),
        [
            ("Straße.md", "STRASSE.md"),
            ("Cafe\u0301.md", "CAF\u00c9.md"),
        ],
    )
    @pytest.mark.anyio
    async def test_unlink_matches_folded_spelling(
        self, tmp_path: PathLike[str], stored: str, requested: str
    ) -> None:
        """A symlink only _fold_text equates is unlinked."""
        parent = AnyioPath(tmp_path)
        link = parent / stored
        await link.symlink_to("target.md", target_is_directory=False)

        await _mod._unlink_case_colliding_symlinks(parent, requested)  # noqa: SLF001

        assert not await link.is_symlink()


class TestUniqueTempName:
    """Tests for the _unique_temp_name helper."""

    def test_one_destination_gets_distinct_names(self) -> None:
        """Two writers of one destination must never share a temp name."""
        first = _mod._unique_temp_name("page.md")  # noqa: SLF001
        second = _mod._unique_temp_name("page.md")  # noqa: SLF001

        assert first != second
        pattern = re.compile(r"^\..+\.\d+\.\d+~$")
        assert pattern.match(first)
        assert pattern.match(second)


class TestGetImageFilename:
    """Tests for the _get_image_filename function."""

    def test_lagrange_query_string_stripped(self) -> None:
        """Query strings should be stripped before deriving the filename."""
        img = BeautifulSoup(
            '<img src="https://upload.wikimedia.org/wikipedia/commons/8/8e/'
            "Lagrange_portrait.jpg?utm_source=en.wikipedia.org"
            '&amp;utm_campaign=parser&amp;utm_content=thumbnail"/>',
            "html.parser",
        ).find("img")
        assert isinstance(img, Tag)
        result = _mod._get_image_filename(img)  # noqa: SLF001
        assert result == "Lagrange portrait.jpg"

    def test_lagrange_clean_upload_url(self) -> None:
        """A clean upload URL without query should yield the same filename."""
        img = BeautifulSoup(
            '<img src="https://upload.wikimedia.org/wikipedia/commons/8/8e/'
            'Lagrange_portrait.jpg"/>',
            "html.parser",
        ).find("img")
        assert isinstance(img, Tag)
        result = _mod._get_image_filename(img)  # noqa: SLF001
        assert result == "Lagrange portrait.jpg"

    def test_filename_from_thumb_host_thumbnail(self) -> None:
        """Thumbnail URLs on thumb.wikimedia.org yield the original filename."""
        img = BeautifulSoup(
            '<img src="//thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/'
            "Einstein_patentoffice.jpg/250px-Einstein_patentoffice.jpg"
            '?utm_source=en.wikipedia.org"/>',
            "html.parser",
        ).find("img")
        assert isinstance(img, Tag)
        result = _mod._get_image_filename(img)  # noqa: SLF001
        assert result == "Einstein patentoffice.jpg"

    def test_filename_from_thumb_host_percent_encoded(self) -> None:
        """Percent-encoded thumb-host filenames are decoded."""
        img = BeautifulSoup(
            '<img src="//thumb.wikimedia.org/wikipedia/commons/thumb/2/29/'
            'Sinh%2Bcosh%2Btanh.svg/250px-Sinh%2Bcosh%2Btanh.svg.png"/>',
            "html.parser",
        ).find("img")
        assert isinstance(img, Tag)
        result = _mod._get_image_filename(img)  # noqa: SLF001
        assert result == "Sinh+cosh+tanh.svg"

    @pytest.mark.parametrize(
        ("url", "expected"),
        [
            (
                "//thumb.wikimedia.org/wikipedia/commons/transcoded/9/93/"
                "X.ogv/X.ogv.480p.vp9.webm",
                "X.ogv",
            ),
            (
                "//thumb.wikimedia.org/wikipedia/en/transcoded/9/93/"
                "X.ogv/X.ogv.360p.mpeg4.mov",
                "X.ogv",
            ),
            (
                "//thumb.wikimedia.org/wikipedia/commons/transcoded/2/29/"
                "Sinh%2Bcosh%2Btanh.svg/Sinh%2Bcosh%2Btanh.svg.480p.vp9.webm",
                "Sinh+cosh+tanh.svg",
            ),
            (
                "//thumb.wikimedia.org/wikipedia/commons/transcoded/9/93/"
                "X.ogv/X.ogv.480p.vp9.webm?utm_source=en.wikipedia.org",
                "X.ogv",
            ),
        ],
    )
    def test_filename_from_thumb_host_transcoded(self, url: str, expected: str) -> None:
        """Transcoded URLs on thumb.wikimedia.org yield the source filename.

        The transcoded segment names the derivative, so the original file is
        the directory above it: that is what the archive holds, and a query
        string must not become part of the name.
        """
        img = BeautifulSoup(f'<img src="{url}"/>', "html.parser").find("img")
        assert isinstance(img, Tag)
        result = _mod._get_image_filename(img)  # noqa: SLF001
        assert result == expected


class TestDataMwPayload:
    """Tests for the _data_mw_payload function."""

    @staticmethod
    def _div(data_mw: str | None) -> Tag:
        """Return a ``<div>`` whose ``data-mw`` attribute is *data_mw*."""
        attribute = "" if data_mw is None else f" data-mw='{data_mw}'"
        div = BeautifulSoup(f"<div{attribute}></div>", "html.parser").find("div")
        assert isinstance(div, Tag)
        return div

    def test_valid_payload_returns_attrs_and_body(self) -> None:
        """A payload invoking the named extension yields its attrs and body."""
        div = BeautifulSoup(
            '<div data-mw=\'{"name": "syntaxhighlight", '
            '"attrs": {"lang": "python"}, '
            '"body": {"extsrc": "print(1)"}}\'></div>',
            "html.parser",
        ).find("div")
        assert isinstance(div, Tag)
        payload = _mod._data_mw_payload(div, "syntaxhighlight")  # noqa: SLF001
        assert payload is not None
        assert payload.attrs == {"lang": "python"}
        assert payload.body == {"extsrc": "print(1)"}

    @pytest.mark.parametrize(
        "data_mw",
        [
            pytest.param(None, id="missing"),
            pytest.param("{not json", id="invalid-json"),
            pytest.param('["syntaxhighlight"]', id="not-a-dict"),
            pytest.param('{"name": "math", "body": {}}', id="wrong-name"),
            pytest.param('{"name": "syntaxhighlight"}', id="missing-body"),
            pytest.param(
                '{"name": "syntaxhighlight", "body": "print(1)"}',
                id="non-dict-body",
            ),
        ],
    )
    def test_unusable_payload_returns_none(self, data_mw: str | None) -> None:
        """A missing, malformed, or unrelated payload yields ``None``."""
        div = self._div(data_mw)
        assert _mod._data_mw_payload(div, "syntaxhighlight") is None  # noqa: SLF001

    @pytest.mark.parametrize(
        "data_mw",
        [
            pytest.param(
                '{"name": "syntaxhighlight", "body": {"extsrc": "x"}}',
                id="missing-attrs",
            ),
            pytest.param(
                '{"name": "syntaxhighlight", "attrs": ["lang"],'
                ' "body": {"extsrc": "x"}}',
                id="non-dict-attrs",
            ),
        ],
    )
    def test_unusable_attrs_becomes_empty_mapping(self, data_mw: str) -> None:
        """A missing or non-mapping ``attrs`` yields an empty mapping.

        ``_syntaxhighlight_source`` reads its ``lang`` default off ``attrs``,
        so the substitution has to hand back a mapping it can index.
        """
        div = self._div(data_mw)
        payload = _mod._data_mw_payload(div, "syntaxhighlight")  # noqa: SLF001
        assert payload is not None
        assert payload.attrs == {}
        assert payload.body == {"extsrc": "x"}


class TestBalanceBrackets:
    """Tests for the _balance_brackets function."""

    @pytest.mark.parametrize(
        ("input_text", "expected"),
        [
            # Category 1: No brackets / trivial
            ("", ""),
            ("hello world", "hello world"),
            ("   ", "   "),
            # Category 2: Single balanced pair
            ("[Dirac equation]", "[Dirac equation]"),
            ("the [equation]", "the [equation]"),
            # Category 3: Lone unbalanced brackets
            ("[", R"\["),
            ("]", R"\]"),
            ("abc[def", R"abc\[def"),
            ("abc]def", R"abc\]def"),
            # Category 4: Multiple brackets — mixed balance
            ("[a][b][c]", "[a][b][c]"),
            ("abc]def[ghi]", R"abc\]def[ghi]"),
            ("][", R"\]\["),
            ("[[a]", R"\[[a]"),
            ("[[a]]", "[[a]]"),
            # Category 5: Consecutive unbalanced of same type
            ("]]]", R"\]\]\]"),
            ("[[[", R"\[\[\["),
            ("]][[", R"\]\]\[\["),
            # Category 6: Nested brackets
            ("[[inner] outer]", "[[inner] outer]"),
            ("[[[deep]]]", "[[[deep]]]"),
            ("[[inner]", R"\[[inner]"),
            ("[outer[inner]", R"\[outer[inner]"),
            # Category 7: Real-world Markdown links (Commons API descriptions)
            ("the[Dirac equation](url)", "the[Dirac equation](url)"),
            (
                "see[link text](https://example.org)",
                "see[link text](https://example.org)",
            ),
            (
                "A description with [link](url) and [another](url2)",
                "A description with [link](url) and [another](url2)",
            ),
            # Category 8: The actual Modernphysicsfields.svg alt text
            (
                "A simplified view of the history of physics, showing the[Dirac equation]"
                "(https://en.wikipedia.org/wiki/Dirac_equation) which unifies quantum "
                "mechanics with special relativity, as well as the[Standard Model]"
                "(https://en.wikipedia.org/wiki/Standard_Model) and a possible[theory of "
                "everything](https://en.wikipedia.org/wiki/Theory_of_everything). These "
                "days the search continues.",
                "A simplified view of the history of physics, showing the[Dirac equation]"
                "(https://en.wikipedia.org/wiki/Dirac_equation) which unifies quantum "
                "mechanics with special relativity, as well as the[Standard Model]"
                "(https://en.wikipedia.org/wiki/Standard_Model) and a possible[theory of "
                "everything](https://en.wikipedia.org/wiki/Theory_of_everything). These "
                "days the search continues.",
            ),
            # Category 9: Input already containing backslash-escaped brackets
            (R"\[literal\]", R"\[literal\]"),
            (R"text \[ literal ]", R"text \[ literal ]"),
        ],
    )
    def test_balance_brackets(self, input_text: str, expected: str) -> None:
        """Verify bracket-balancing behaves correctly for the given case."""
        assert _mod._balance_brackets(input_text) == expected  # noqa: SLF001


# ---------------------------------------------------------------------------
# MediaWiki legacy fragment decoding
# ---------------------------------------------------------------------------


class TestDecodeLegacyFragment:
    """Tests for the single-pass legacy fragment scanner."""

    def test_unicode_escape(self) -> None:
        """En-dash (E2 80 93) should be decoded from a .HH run."""
        assert (
            _mod._decode_legacy_fragment("The%20Segal.E2.80.93Bargmann")  # noqa: SLF001
            == "The Segal\u2013Bargmann"
        )

    def test_ascii_punctuation_escapes(self) -> None:
        """Standard ASCII punctuation escapes should be decoded."""
        assert _mod._decode_legacy_fragment("a.22b") == 'a"b'  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.27b") == "a'b"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.28b") == "a(b"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.29b") == "a)b"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.2Cb") == "a,b"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.3Db") == "a=b"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.3Fb") == "a?b"  # noqa: SLF001

    def test_literal_set_preserved(self) -> None:
        """Runs whose bytes are in the literal set stay verbatim."""
        assert _mod._decode_legacy_fragment("math_Eq.1") == "math_Eq.1"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.2Eb") == "a.2Eb"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.3Ab") == "a.3Ab"  # noqa: SLF001
        assert _mod._decode_legacy_fragment("a.7Ab") == "a.7Ab"  # noqa: SLF001

    def test_control_char_stays_literal(self) -> None:
        """A .19 sequence decodes to a control byte, so it stays verbatim.

        MediaWiki replaces spaces with underscores before encoding and no
        anchor holds a control character, so such a run can only be a literal
        dot followed by two hex digits.
        """
        assert _mod._decode_legacy_fragment("al.1994") == "al.1994"  # noqa: SLF001

    def test_space_byte_stays_literal(self) -> None:
        """A .20 sequence decodes to a space, which the encoder never emits."""
        assert _mod._decode_legacy_fragment("Sec.2004") == "Sec.2004"  # noqa: SLF001

    def test_percent_escape_decoded(self) -> None:
        """Percent-encoded runs should be decoded."""
        assert _mod._decode_legacy_fragment("Schr%C3%B6dinger") == "Schr\u00f6dinger"  # noqa: SLF001

    def test_mixed_percent_and_legacy(self) -> None:
        """Both escape types in one source should each be decoded."""
        result = _mod._decode_legacy_fragment("A.E2.80.93B%20C")  # noqa: SLF001
        assert result == "A\u2013B C"

    def test_no_rescan_decoded_percent(self) -> None:
        """A decoded .25 (literal %) must not be re-scanned as percent."""
        assert _mod._decode_legacy_fragment("A.25B%20C") == "A%B C"  # noqa: SLF001

    def test_percent25_no_rescan(self) -> None:
        """%25 (percent-encoded %) followed by hex text must not leak."""
        assert _mod._decode_legacy_fragment("A%2528B") == "A%28B"  # noqa: SLF001

    def test_invalid_utf8_preserved(self) -> None:
        """A run that is not valid UTF-8 stays literal."""
        # 0x80 alone: a continuation byte, invalid as a start byte.
        assert _mod._decode_legacy_fragment("a.80b") == "a.80b"  # noqa: SLF001

    def test_lowercase_hex_accepted(self) -> None:
        """Lowercase hex should be accepted defensively."""
        result = _mod._decode_legacy_fragment("a.e2.80.93b")  # noqa: SLF001
        assert result == "a\u2013b"

    def test_literal_text_copied(self) -> None:
        """Non-escape text is copied verbatim."""
        assert _mod._decode_legacy_fragment("hello world") == "hello world"  # noqa: SLF001

    def test_greek_omega(self) -> None:
        """CF.89 → ω (omega)."""
        assert _mod._decode_legacy_fragment(".CF.89") == "\u03c9"  # noqa: SLF001

    def test_empty_string(self) -> None:
        """An empty fragment returns empty."""
        assert _mod._decode_legacy_fragment("") == ""  # noqa: SLF001


class TestPlainFragment:
    """Tests for _plain_fragment decoding."""

    def test_legacy_escapes_decoded(self) -> None:
        """A legacy escape run decodes without needing a known anchor."""
        result = _mod._plain_fragment("The%20Segal.E2.80.93Bargmann%20transform")  # noqa: SLF001
        assert result == "The Segal\u2013Bargmann transform"

    def test_apostrophe_escape_decoded(self) -> None:
        """A dot-escaped apostrophe decodes, which is the whole point."""
        result = _mod._plain_fragment("einstein.27s%20theory")  # noqa: SLF001
        assert result == "einstein's theory"

    def test_literal_dot_before_digits_stays_literal(self) -> None:
        """A dot followed by two hex digits is a literal dot, not an escape."""
        assert _mod._plain_fragment("al.1994") == "al.1994"  # noqa: SLF001
        assert _mod._plain_fragment("Section.2004") == "Section.2004"  # noqa: SLF001

    def test_escaped_percent_decodes(self) -> None:
        """A run decoding to ``%`` is printable, so it decodes."""
        result = _mod._plain_fragment("50.25_of_it")  # noqa: SLF001
        assert result == "50%_of_it"

    def test_literal_reading_wins_when_only_it_names_an_anchor(self) -> None:
        """A known anchor beats a plausible decoding of the same run."""
        result = _mod._plain_fragment(  # noqa: SLF001
            "Section.28", known_fragments=frozenset({"Section.28"})
        )
        assert result == "Section.28"

    def test_decoded_reading_wins_when_only_it_names_an_anchor(self) -> None:
        """A known anchor that needs decoding is decoded."""
        result = _mod._plain_fragment(  # noqa: SLF001
            "x.E2.80.93y", known_fragments=frozenset({"x\u2013y"})
        )
        assert result == "x\u2013y"

    def test_percent_escapes_decoded(self) -> None:
        """Percent-only fragments decode via unquote."""
        result = _mod._plain_fragment("Schr%C3%B6dinger_equation")  # noqa: SLF001
        assert result == "Schr\u00f6dinger_equation"

    def test_plain_text_unchanged(self) -> None:
        """Plain text passes through unchanged."""
        assert _mod._plain_fragment("hello") == "hello"  # noqa: SLF001


class TestCorpusNamesAreCanonical:
    """Every name on disk is what the corrected sanitiser would produce."""

    def test_no_note_or_redirect_needs_renaming(self) -> None:
        """Every on-disk name is already what the sanitiser writes."""
        offenders = []
        for root, dirs, names in os.walk("general"):
            dirs[:] = [directory for directory in dirs if not directory.startswith(".")]
            for name in names:
                if not name.endswith(".md"):
                    continue
                stem = name.removesuffix(".md")
                if _fix_stem(stem) != stem:
                    offenders.append(os.path.join(root, name))
        assert offenders == []


class TestFixNameMaybe:
    """Tests for the _fix_name_maybe function."""

    def test_dead_lowercase_names_map_branch_removed(self) -> None:
        """The duplicate lowered-names_map return branch must not exist."""
        source = inspect.getsource(_mod._fix_name_maybe)
        assert (
            "if lowered in names_map:\n            return names_map[lowered]"
            not in source
        )

    def test_docstring_documents_heading_fragment_authority(self) -> None:
        """Docstring states heading spelling authority and fragment normalization."""
        doc = " ".join((_mod._fix_name_maybe.__doc__ or "").lower().split())
        assert "heading keeps the spelling its own text carries" in doc
        assert "fragment naming that heading keeps it too" in doc
        assert "cross-document fragment is normalised" in doc


class TestEncodeStem:
    """Tests for _encode_stem percent-encoding of sanitised stems."""

    def test_an_underscore_becomes_its_percent_escape_from_star(self) -> None:
        """Underscore produced by _fix_stem replacing * is escaped too."""
        assert _encode_stem("C*-algebra") == "C%5F-algebra"

    def test_a_literal_underscore_becomes_its_percent_escape(self) -> None:
        """A literal underscore is not touched by _fix_stem, so _encode_stem escapes it."""
        assert _encode_stem("a_b") == "a%5Fb"
