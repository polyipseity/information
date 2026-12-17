"""Tests for scripts/convert_wiki/api.py.

These tests cover the API request, redirect resolution, and cache functions.
"""

import json
import warnings
from collections.abc import Mapping
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from os import PathLike
from pathlib import Path as PathlibPath
from typing import cast

import anyio
import pytest
from aiohttp import ClientSession
from anyio import Path
from bs4 import BeautifulSoup, Tag
from yarl import URL

from scripts.convert_wiki import api as _mod
from scripts.convert_wiki import config
from scripts.convert_wiki.config import _CACHE_TTL
from scripts.convert_wiki.types import _RedirectInfo, _RedirectStatus
from scripts.convert_wiki.utils import _data_mw_payload

"""Directory of snapshot input and expected files."""
_SNAPSHOT_DIR = PathlibPath(__file__).resolve(strict=True).parent / "snapshots"

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


def _snapshot_aux_names() -> list[str]:
    """Return the snapshot names that carry auxiliary data."""
    return sorted(
        path.name[: -len(".aux.json")] for path in _SNAPSHOT_DIR.glob("*.aux.json")
    )


def _fake_session(response: Mapping[str, object]) -> ClientSession:
    """Return a session stub that answers every request with *response*."""

    class _Response:
        """Minimal stand-in for an aiohttp response."""

        status = 200

        async def json(self) -> Mapping[str, object]:
            """Return the canned body."""
            return response

        async def __aenter__(self) -> "_Response":
            """Return self as the context manager."""
            return self

        async def __aexit__(self, *args: object) -> None:
            """Discard the exit arguments."""

    class _Session:
        """Minimal stand-in for an aiohttp client session."""

        @staticmethod
        def get(url: object) -> _Response:
            """Return a canned response."""
            return _Response()

    return cast(ClientSession, _Session())


class TestCollectLinkTitles:
    """Tests for _collect_link_titles function."""

    def test_collects_titles(self) -> None:
        """Should collect titles from <a> tags with title attributes."""

        html = BeautifulSoup(
            '<a title="Main Page" href="/wiki/Main_Page">Main</a>'
            '<a title="Python" href="/wiki/Python">Python</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "Main Page" in titles
        assert "Python" in titles

    def test_skips_selflink_class(self) -> None:
        """Should skip links with mw-selflink class."""

        html = BeautifulSoup(
            '<a class="mw-selflink" title="Same Page" href="/wiki/Same">Same</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "Same Page" not in titles

    def test_skips_file_description(self) -> None:
        """Should skip links with mw-file-description class."""

        html = BeautifulSoup(
            '<a class="mw-file-description" title="File:Example.jpg" href="..."></a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "File:Example.jpg" not in titles

    def test_skips_extiw(self) -> None:
        """Should skip interwiki links (extiw class)."""

        html = BeautifulSoup(
            '<a class="extiw" title="fr:Bonjour" href="...">Bonjour</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "fr:Bonjour" not in titles

    def test_skips_new_pages(self) -> None:
        """Should skip links with 'new' class (non-existent pages)."""

        html = BeautifulSoup(
            '<a class="new" title="NonExistent" href="...">missing</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "NonExistent" not in titles

    def test_skips_no_title(self) -> None:
        """Should skip <a> tags without title attribute."""

        html = BeautifulSoup(
            '<a href="/wiki/Page">Page</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert len(titles) == 0

    def test_returns_set(self) -> None:
        """Should return a set (no duplicates)."""

        html = BeautifulSoup(
            '<a title="Page" href="/wiki/Page">P1</a>'
            '<a title="Page" href="/wiki/Page">P2</a>',
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert len(titles) == 1

    def test_skips_mw_cite_backlink(self) -> None:
        """Citation jump-back anchors must not be resolved as article redirects."""

        html_path = _SNAPSHOT_DIR / "modern physics.input.html"
        html = BeautifulSoup(html_path.read_text(encoding="UTF-8"), "html.parser")
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "Jump up" not in titles

    def test_skips_referenced_by_rel(self) -> None:
        """Anchors with mw:referencedBy are citation UI, not article links."""

        html = BeautifulSoup(
            '<span class="mw-cite-backlink">'
            '<a title="Jump up" rel="mw:referencedBy" href="#cite_ref-1"></a>'
            "</span>",
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001
        assert "Jump up" not in titles


class TestRedirectCache:
    """Tests for _load_redirect_cache and _save_redirect_cache."""

    @pytest.mark.anyio
    async def test_save_and_load(self, tmp_path: PathLike[str]) -> None:
        """Should round-trip cache data through JSON."""
        path = Path(tmp_path) / "redirect_cache.json"
        cache = {
            "A": _RedirectInfo(to="B", tofragment=""),  # noqa: SLF001
            "C": _RedirectInfo(to="D", tofragment="s"),  # noqa: SLF001
            "E": _RedirectInfo(to="E"),  # noqa: SLF001  # non-redirect
        }
        await _mod._save_redirect_cache(cache, cache_path=path)  # noqa: SLF001
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert len(loaded) == 3
        assert loaded["A"].to == "B"
        assert loaded["A"].tofragment == ""
        assert loaded["C"].tofragment == "s"
        assert loaded["E"].to == "E"
        # cached_at should be set on round-trip
        assert isinstance(loaded["A"].cached_at, str) and loaded["A"].cached_at

    @pytest.mark.anyio
    async def test_two_concurrent_saves_both_succeed(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A second writer must not corrupt or block on the first's temp file."""
        path = Path(tmp_path) / "concurrent.json"
        cache_a = {"A": _RedirectInfo(to="B")}  # noqa: SLF001
        cache_b = {"C": _RedirectInfo(to="D")}  # noqa: SLF001

        async with anyio.create_task_group() as tg:
            tg.start_soon(_mod._save_redirect_cache, cache_a, path)  # noqa: SLF001
            tg.start_soon(_mod._save_redirect_cache, cache_b, path)  # noqa: SLF001

        published = json.loads(
            (PathlibPath(tmp_path) / "concurrent.json").read_text(encoding="UTF-8")
        )
        assert set(published) in ({"A"}, {"C"})

    @pytest.mark.anyio
    async def test_save_does_not_block_the_event_loop(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A big cache is encoded off the loop, so a ticker keeps ticking."""
        path = Path(tmp_path) / "large.json"
        cache = {
            f"Title {index}": _RedirectInfo(to=f"Target {index}")  # noqa: SLF001
            for index in range(20_000)
        }
        ticks = 0

        async def ticker() -> None:
            """Count how often the loop gets to run while the save awaits."""
            nonlocal ticks
            while True:
                ticks += 1
                await anyio.sleep(0.005)

        async with anyio.create_task_group() as tg:
            tg.start_soon(ticker)
            await _mod._save_redirect_cache(cache, cache_path=path)  # noqa: SLF001
            tg.cancel_scope.cancel()

        assert ticks >= 3
        assert "Title 1" in _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001

    def test_load_missing_file(self, tmp_path: PathLike[str]) -> None:
        """Should return empty dict when cache file does not exist."""
        path = Path(tmp_path) / "nonexistent.json"
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert loaded == {}

    @pytest.mark.anyio
    async def test_load_corrupted_file(self, tmp_path: PathLike[str]) -> None:
        """Should return empty dict when cache file is corrupted."""
        path = Path(tmp_path) / "corrupt.json"
        await path.write_text("{bad json}", encoding="UTF-8")
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert loaded == {}

    @pytest.mark.anyio
    async def test_load_expired_ttl(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Should skip entries with expired cached_at."""

        path = Path(tmp_path) / "old_entries.json"
        old_ts = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat()
        await path.write_text(
            json.dumps({"X": {"to": "Y", "tofragment": "", "cached_at": old_ts}}),
            encoding="UTF-8",
        )
        monkeypatch.setattr(config, "_CACHE_TTL", timedelta(days=1))
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert loaded == {}

    @pytest.mark.anyio
    async def test_old_format_missing_cached_at_skipped(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Should skip entries without cached_at (old-format, no producer)."""

        path = Path(tmp_path) / "old_format.json"
        await path.write_text(
            json.dumps({"X": {"to": "Y", "tofragment": ""}}),
            encoding="UTF-8",
        )
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert loaded == {}

    @pytest.mark.anyio
    async def test_malformed_cached_at_skipped(self, tmp_path: PathLike[str]) -> None:
        """Should skip entries with malformed cached_at."""

        path = Path(tmp_path) / "malformed.json"
        await path.write_text(
            json.dumps(
                {"X": {"to": "Y", "tofragment": "", "cached_at": "not-a-timestamp"}}
            ),
            encoding="UTF-8",
        )
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert loaded == {}

    @pytest.mark.anyio
    async def test_naive_cached_at_treated_as_utc(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A naive cached_at is UTC, so TTL still applies instead of crashing."""

        now = datetime.now(timezone.utc).replace(tzinfo=None)
        path = Path(tmp_path) / "naive.json"
        await path.write_text(
            json.dumps(
                {
                    "Fresh": {"to": "Target", "cached_at": now.isoformat()},
                    "Stale": {
                        "to": "Target",
                        "cached_at": (now - timedelta(days=2)).isoformat(),
                    },
                }
            ),
            encoding="UTF-8",
        )
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert set(loaded) == {"Fresh"}

    @pytest.mark.anyio
    async def test_bad_cached_at_skips_only_its_entry(
        self, tmp_path: PathLike[str]
    ) -> None:
        """One unparsable timestamp must not discard the whole cache."""

        path = Path(tmp_path) / "mixed.json"
        await path.write_text(
            json.dumps(
                {
                    "Good": {
                        "to": "Target",
                        "cached_at": datetime.now(timezone.utc).isoformat(),
                    },
                    "Bad": {"to": "Target", "cached_at": "yesterday"},
                }
            ),
            encoding="UTF-8",
        )
        loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
        assert set(loaded) == {"Good"}

    def test_default_ttl_is_one_day(self) -> None:
        """Default cache TTL should be exactly 1 day."""
        assert _CACHE_TTL == timedelta(days=1)  # noqa: SLF001


class TestApiRequest:
    """Tests for _api_request."""

    @pytest.mark.anyio
    async def test_error_body_raises(self) -> None:
        """A 200 response carrying an error body must raise, not be parsed."""

        response = {
            "error": {
                "code": "badvalue",
                "info": "Unrecognized value for parameter 'titles'.",
            }
        }
        with pytest.raises(ValueError, match=r"badvalue.*Unrecognized value"):
            await _mod._api_request(  # noqa: SLF001
                _fake_session(response), {"action": "query"}
            )

    @pytest.mark.anyio
    async def test_error_body_missing_info_omits_none(self) -> None:
        """An error body with no info must name the present code, not 'None'."""

        response = {"error": {"code": "badvalue"}}
        with pytest.raises(ValueError, match=r"badvalue") as exc_info:
            await _mod._api_request(  # noqa: SLF001
                _fake_session(response), {"action": "query"}
            )
        assert "None" not in str(exc_info.value)

    @pytest.mark.anyio
    async def test_error_body_missing_code_omits_none(self) -> None:
        """An error body with no code must name the present info, not 'None'."""

        response = {"error": {"info": "Unrecognized value for parameter 'titles'."}}
        with pytest.raises(
            ValueError, match=r"Unrecognized value for parameter"
        ) as exc_info:
            await _mod._api_request(  # noqa: SLF001
                _fake_session(response), {"action": "query"}
            )
        assert "None" not in str(exc_info.value)

    @pytest.mark.anyio
    async def test_error_body_missing_code_and_info_omits_none(self) -> None:
        """An error body with no code or info must not render 'None: None'."""

        response = {"error": {}}
        with pytest.raises(ValueError, match=r"API error") as exc_info:
            await _mod._api_request(  # noqa: SLF001
                _fake_session(response), {"action": "query"}
            )
        assert "None" not in str(exc_info.value)


class TestResolveRedirects:
    """Tests for _resolve_redirects function."""

    def test_all_cached(self) -> None:
        """Should skip API call when all titles are already in cache."""

        async def run() -> None:
            """Run the async test body."""
            cache = {
                "Page A": _RedirectInfo(to="Page A"),  # noqa: SLF001
                "Page B": _RedirectInfo(to="Page B"),  # noqa: SLF001
            }
            titles = {"Page A", "Page B"}

            class MockSession:
                """Mock aiohttp ClientSession."""

                def get(self, url):
                    """Assert no API call is made (all cached)."""
                    msg = "API call should not be made"
                    raise RuntimeError(msg)

            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                cache,
                cache_path=PathlibPath("/tmp/unused.json"),
            )
            assert result["Page A"].to == "Page A"
            assert result["Page B"].to == "Page B"
            assert len(result) == 2

        anyio.run(run, backend="asyncio")

    def test_resolves_redirect(self, tmp_path: PathLike[str]) -> None:
        """Should resolve redirect via API and cache the result."""

        cache_path = Path(tmp_path) / "redirect_cache.json"

        async def run() -> None:
            """Run the async test body."""
            cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
            titles = {"Redirect to Page"}

            class MockResponse:
                """Mock aiohttp response returning redirect JSON."""

                status = 200

                async def json(self):
                    """Return redirect API response."""
                    return {
                        "query": {
                            "redirects": [
                                {
                                    "from": "Redirect to Page",
                                    "to": "Actual Page",
                                    "tofragment": "",
                                }
                            ],
                            "pages": [{"pageid": 1, "ns": 0, "title": "Actual Page"}],
                        }
                    }

                async def __aenter__(self):
                    """Return self as context manager."""
                    return self

                async def __aexit__(self, *args):
                    """No-op cleanup."""
                    pass

            class MockGet:
                """Mock aiohttp get callable."""

                def __call__(self, url):
                    """Return a mock response."""
                    return MockResponse()

            class MockSession:
                """Mock aiohttp ClientSession."""

                get = MockGet()

            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                cache,
                cache_path=cache_path,
            )
            assert result["Redirect to Page"].to == "Actual Page"

        anyio.run(run, backend="asyncio")

    def test_redirect_with_fragment(self, tmp_path: PathLike[str]) -> None:
        """Should preserve tofragment from API response."""

        cache_path = Path(tmp_path) / "redirect_cache.json"

        async def run() -> None:
            """Run the async test body."""
            cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
            titles = {"Dest with Anchor"}

            class MockResponse:
                """Mock aiohttp response returning fragment redirect JSON."""

                status = 200

                async def json(self):
                    """Return redirect API response with fragment."""
                    return {
                        "query": {
                            "redirects": [
                                {
                                    "from": "Dest with Anchor",
                                    "to": "Destination",
                                    "tofragment": "section",
                                }
                            ],
                            "pages": [{"pageid": 1, "ns": 0, "title": "Destination"}],
                        }
                    }

                async def __aenter__(self):
                    """Return self as context manager."""
                    return self

                async def __aexit__(self, *args):
                    """No-op cleanup."""
                    pass

            class MockGet:
                """Mock aiohttp get callable."""

                def __call__(self, url):
                    """Return a mock response."""
                    return MockResponse()

            class MockSession:
                """Mock aiohttp ClientSession."""

                get = MockGet()

            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                cache,
                cache_path=cache_path,
            )
            assert result["Dest with Anchor"].tofragment == "section"

        anyio.run(run, backend="asyncio")

    def test_non_redirect_resolved_to_self(self, tmp_path: PathLike[str]) -> None:
        """Should map non-redirect pages to themselves in cache."""

        cache_path = Path(tmp_path) / "redirect_cache.json"

        async def run() -> None:
            """Run the async test body."""
            cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
            titles = {"Normal Page"}

            class MockResponse:
                """Mock aiohttp response returning self-redirect JSON."""

                status = 200

                async def json(self):
                    """Return API response with no redirects."""
                    return {
                        "query": {
                            "redirects": [],
                            "pages": [{"pageid": 10, "ns": 0, "title": "Normal Page"}],
                        }
                    }

                async def __aenter__(self):
                    """Return self as context manager."""
                    return self

                async def __aexit__(self, *args):
                    """No-op cleanup."""
                    pass

            class MockGet:
                """Mock aiohttp get callable."""

                def __call__(self, url):
                    """Return a mock response."""
                    return MockResponse()

            class MockSession:
                """Mock aiohttp ClientSession."""

                get = MockGet()

            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                cache,
                cache_path=cache_path,
            )
            assert result["Normal Page"].to == "Normal Page"

        anyio.run(run, backend="asyncio")

    @pytest.mark.anyio
    async def test_unanswered_titles_are_left_uncached(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A batch that omits a title must not cache it as a non-redirect."""

        response = {
            "batchcomplete": True,
            "query": {"pages": [{"title": "Alpha", "missing": True}]},
        }
        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        with pytest.warns(UserWarning, match=r"unanswered redirect titles.*Beta"):
            await _mod._resolve_redirects(  # noqa: SLF001
                _fake_session(response),
                {"Alpha", "Beta"},
                cache,
                cache_path=Path(tmp_path) / "c.json",
            )
        assert "Alpha" in cache
        assert "Beta" not in cache, "an unanswered title must be retried next run"

    @pytest.mark.anyio
    async def test_unanswered_title_warnings_are_not_deduped_across_calls(
        self, tmp_path: PathLike[str]
    ) -> None:
        """Different unanswered titles must both warn under the default filter."""

        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("default")
            # Both calls share one source line so the default filter's
            # (message, category, line) key differs only by the titles.
            for index, titles in enumerate(({"Missing One"}, {"Missing Two"})):
                await _mod._resolve_redirects(  # noqa: SLF001
                    _fake_session({"batchcomplete": True, "query": {"pages": []}}),
                    titles,
                    cache,
                    cache_path=Path(tmp_path) / f"c{index}.json",
                )
        messages = [str(warning.message) for warning in caught]
        assert any("Missing One" in message for message in messages)
        assert any("Missing Two" in message for message in messages)
        unanswered = [m for m in messages if "unanswered redirect titles" in m]
        assert len(unanswered) == 2

    @pytest.mark.anyio
    async def test_normalized_title_is_cached_under_canonical_title(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A normalised title gets one entry, keyed by the canonical title."""

        response = {
            "batchcomplete": True,
            "query": {
                "normalized": [{"from": "beta", "to": "Beta"}],
                "redirects": [],
                "pages": [{"title": "Beta"}],
            },
        }
        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        result = await _mod._resolve_redirects(  # noqa: SLF001
            _fake_session(response),
            {"beta"},
            cache,
            cache_path=Path(tmp_path) / "c.json",
        )
        assert list(cache) == ["Beta"]
        assert result["beta"] == cache["Beta"]

    @pytest.mark.anyio
    async def test_redirect_lookup_drops_legacy_requested_title_key(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A normalized redirect hit should not leave the requested title cached."""

        response = {
            "batchcomplete": True,
            "query": {
                "normalized": [{"from": "beta", "to": "Beta"}],
                "redirects": [
                    {"from": "beta", "to": "Beta target", "tofragment": ""},
                    {"from": "Beta", "to": "Beta target", "tofragment": ""},
                ],
                "pages": [{"title": "Beta target"}],
            },
        }
        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        result = await _mod._resolve_redirects(  # noqa: SLF001
            _fake_session(response),
            {"beta"},
            cache,
            cache_path=Path(tmp_path) / "c.json",
        )
        assert "Beta" in cache
        assert "beta" not in cache
        assert result["beta"].to == "Beta target"

    @pytest.mark.anyio
    async def test_pages_hit_drops_overlapping_requested_title_key(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A normalized pages hit must not leave the requested title beside canonical."""

        response = {
            "batchcomplete": True,
            "query": {
                "normalized": [{"from": "beta", "to": "Beta"}],
                # "beta" (not "Beta") in redirects is deliberate: the response
                # reaches the pages-hit branch, overlapping the stale requested key.
                "redirects": [
                    {"from": "beta", "to": "Beta target", "tofragment": ""},
                ],
                "pages": [{"title": "Beta"}],
            },
        }
        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        result = await _mod._resolve_redirects(  # noqa: SLF001
            _fake_session(response),
            {"beta"},
            cache,
            cache_path=Path(tmp_path) / "c.json",
        )
        assert list(cache) == ["Beta"]
        assert result["beta"] == cache["Beta"]
        assert result["beta"].to == "Beta"

    @pytest.mark.anyio
    async def test_normalized_requested_title_uses_canonical_redirect_hit(
        self, tmp_path: PathLike[str]
    ) -> None:
        """A normalized title resolves through a redirect entry keyed by canonical."""

        response = {
            "batchcomplete": True,
            "query": {
                "normalized": [{"from": "beta", "to": "Beta"}],
                "redirects": [
                    {"from": "Beta", "to": "Beta target", "tofragment": "History"},
                ],
                "pages": [{"title": "Beta target"}],
            },
        }
        cache: dict[str, _RedirectInfo] = {}  # noqa: SLF001
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            result = await _mod._resolve_redirects(  # noqa: SLF001
                _fake_session(response),
                {"beta"},
                cache,
                cache_path=Path(tmp_path) / "c.json",
            )

        assert not [
            str(w.message)
            for w in caught
            if "unanswered redirect titles" in str(w.message)
        ]
        assert "Beta" in cache
        assert "beta" not in cache
        assert cache["Beta"].to == "Beta target"
        assert cache["Beta"].tofragment == "History"
        assert result["beta"].to == "Beta target"
        assert result["beta"].tofragment == "History"

    def test_expired_cache_triggers_redirect_resolution(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Should re-fetch via API and rewrite cache when cache entries have
        expired."""

        path = Path(tmp_path) / "redirect_cache.json"
        monkeypatch.setattr(config, "_CACHE_TTL", timedelta(days=1))

        async def run() -> None:
            """Run the async test body."""
            # Pre-populate a stale cache file with expired entries on disk.
            old_ts = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat()
            stale_cache = {
                "Page X": _RedirectInfo(to="Page X", cached_at=old_ts),  # noqa: SLF001
                "Page Y": _RedirectInfo(to="Page Y", cached_at=old_ts),  # noqa: SLF001
            }
            await _mod._save_redirect_cache(stale_cache, cache_path=path)  # noqa: SLF001

            # Load cache — expired entries should be skipped.
            loaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
            assert loaded == {}

            titles = {"Page X", "Page Z"}
            api_call_count = 0

            class MockResponse:
                """Mock aiohttp response with typed interface."""

                status = 200

                def __init__(self, data: dict[str, object]) -> None:
                    """Store response data."""
                    self._data = data

                @property
                def headers(self) -> dict[str, str]:
                    """Return empty headers."""
                    return {}

                async def json(self) -> dict[str, object]:
                    """Return stored response data."""
                    return self._data

                async def __aenter__(self) -> "MockResponse":
                    """Return self as context manager."""
                    return self

                async def __aexit__(self, *args: object) -> None:
                    """No-op cleanup."""
                    pass

            class MockGet:
                """Mock aiohttp get callable."""

                @staticmethod
                def __call__(url: object) -> MockResponse:
                    """Return mock response and increment call count."""
                    nonlocal api_call_count
                    api_call_count += 1
                    return MockResponse(
                        {
                            "query": {
                                "redirects": [],
                                "pages": [
                                    {"pageid": i + 1, "ns": 0, "title": t}
                                    for i, t in enumerate(sorted(titles))
                                ],
                            }
                        }
                    )

            class MockSession:
                """Mock aiohttp ClientSession."""

                get = MockGet()

            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                loaded,
                cache_path=path,
            )
            assert api_call_count >= 1
            assert result["Page X"].to == "Page X"
            assert result["Page Z"].to == "Page Z"
            # Cache file should have been rewritten (fresh cached_at).
            reloaded = _mod._load_redirect_cache(cache_path=path)  # noqa: SLF001
            assert "Page X" in reloaded
            assert "Page Z" in reloaded

        anyio.run(run, backend="asyncio")


class TestResolveImageMetadata:
    """Tests for _resolve_image_metadata."""

    @pytest.mark.anyio
    async def test_names_map_rewrites_internal_link_target(self) -> None:
        """A run names_map override must be used for description conversion."""

        description_html = '<a href="./Foo" title="Foo">Foo</a>'
        response = {
            "query": {
                "pages": [
                    {
                        "title": "File:Example.svg",
                        "imageinfo": [
                            {
                                "extmetadata": {
                                    "ImageDescription": {"value": description_html}
                                }
                            }
                        ],
                    }
                ]
            }
        }

        result = await _mod._resolve_image_metadata(  # noqa: SLF001
            _fake_session(response),
            {"File:Example.svg"},
            names_map={"Foo": "bar"},
        )

        assert result["File:Example.svg"] == "[Foo](bar.md)"


class TestResolveRedirectsWithRealResponses:
    """Parsing-correctness tests using real Wikipedia API responses.

    These tests verify that ``_resolve_redirects`` correctly parses the
    actual JSON shape returned by the Wikipedia API. The response data
    was captured live and stored alongside the input fixture so these
    tests remain offline.
    """

    @pytest.mark.anyio
    @pytest.mark.parametrize("name", _snapshot_aux_names())
    async def test_parses_recorded_api_responses(
        self, name: str, tmp_path: PathLike[str]
    ) -> None:
        """Replaying the recorded raw batches must reproduce the stored cache.

        Every snapshot aux fixture records the raw API responses used to build
        its ``redirect_cache``, so the parser stays verified against the real
        Wikipedia response shape for every fixture rather than one.
        """

        cache_path = Path(tmp_path) / "redirect_cache.json"

        aux_path = _SNAPSHOT_DIR / f"{name}.aux.json"
        aux = json.loads(aux_path.read_text(encoding="UTF-8"))
        raw_batches: list[dict[str, object]] = aux["api_responses"]

        # Stand-in for the aiohttp response; each request gets a body assembled
        # from the recorded entries below.
        class MockResponse:
            """Mock aiohttp response with configurable data and status."""

            def __init__(self, data: dict[str, object], status: int = 200) -> None:
                """Store response data and status."""
                self.status = status
                self._data = data

            @property
            def headers(self) -> dict[str, str]:
                """Return empty headers."""
                return {}

            async def json(self) -> dict[str, object]:
                """Return stored response data."""
                return self._data

            async def __aenter__(self) -> "MockResponse":
                """Return self as context manager."""
                return self

            async def __aexit__(self, *args: object) -> None:
                """No-op cleanup."""
                pass

        # The recording requested a set of titles, and a set iterates in
        # hash-seed order, so its batch boundaries cannot be replayed.  Index
        # every recorded entry by the title it answers and rebuild each batch
        # body from those verbatim entries.
        pages_by_title: dict[str, dict[str, object]] = {}
        redirects_by_from: dict[str, dict[str, object]] = {}
        for body in raw_batches:
            query = cast("Mapping[str, object]", body.get("query") or {})
            for page in cast("list[dict[str, object]]", query.get("pages") or []):
                pages_by_title[str(page.get("title", ""))] = page
            for entry in cast("list[dict[str, object]]", query.get("redirects") or []):
                redirects_by_from[str(entry["from"])] = entry

        call_count = 0

        class MockGet:
            """Mock aiohttp get callable."""

            @staticmethod
            def __call__(url: object) -> MockResponse:
                """Return a response body carrying the requested titles."""
                nonlocal call_count
                call_count += 1
                requested = URL(str(url)).query.get("titles", "").split("|")
                return MockResponse(
                    {
                        "batchcomplete": True,
                        "query": {
                            "pages": [
                                pages_by_title[title]
                                for title in requested
                                if title in pages_by_title
                            ],
                            "redirects": [
                                redirects_by_from[title]
                                for title in requested
                                if title in redirects_by_from
                            ],
                        },
                    }
                )

        class MockSession:
            """Mock aiohttp ClientSession."""

            get = MockGet()

        # Replay the titles the fixture recorded as queried. Fixtures written
        # before ``api_titles`` existed were recorded with a cold cache, so
        # their cache keys are exactly that set.
        api_titles = aux.get("api_titles")
        titles = set(aux["redirect_cache"] if api_titles is None else api_titles)

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            result = await _mod._resolve_redirects(  # noqa: SLF001
                cast(ClientSession, MockSession()),
                titles,
                {},
                cache_path=cache_path,
            )

        expected_calls = -(-len(titles) // config._API_MAX_TITLES_PER_REQUEST)  # noqa: SLF001
        assert call_count == expected_calls
        unanswered_warnings = [
            str(warning.message)
            for warning in caught
            if "unanswered redirect titles" in str(warning.message)
        ]
        assert not unanswered_warnings, unanswered_warnings

        # Load the expected cache from the consolidated aux fixture.
        # Strips cached_at from both sides — snapshot data has old timestamps
        # and we don't want equality to depend on them.
        expected_raw = aux["redirect_cache"]

        assert len(result) == len(expected_raw)
        for title, info in expected_raw.items():
            assert title in result, f"Missing title: {title!r}"
            expected = _RedirectInfo(
                to=info["to"], tofragment=info.get("tofragment", "")
            )
            actual = replace(result[title], cached_at="")
            assert actual == expected, f"Mismatch for {title!r}"


def _parsoid_snapshot_names() -> list[str]:
    """Return snapshot names whose input is Parsoid HTML."""
    return sorted(
        path.name[: -len(".input.html")]
        for path in _SNAPSHOT_DIR.glob("* (Parsoid).input.html")
    )


def _math_has_recoverable_tex_source(math: Tag) -> bool:
    """Mirror pipeline recoverability for math TeX source."""
    if str(math.get("alttext", "")).strip():
        return True
    payload = _data_mw_payload(math, "math")
    extsrc = payload.body.get("extsrc") if payload is not None else None
    if isinstance(extsrc, str) and extsrc.strip():
        return True
    annotation = math.find("annotation", attrs={"encoding": "application/x-tex"})
    return isinstance(annotation, Tag) and bool(annotation.get_text().strip())


class TestSnapshotAuxFixtures:
    """Integrity checks for the snapshot aux fixtures.

    An aux fixture only stays meaningful while it describes its own
    ``input.html``: every collected link title must be cached, and the
    recorded batches must be able to carry every queried title.
    """

    @pytest.mark.parametrize("name", _snapshot_aux_names())
    def test_fixture_matches_input_html(self, name: str) -> None:
        """The aux fixture must cover exactly the input HTML's link titles."""
        aux = json.loads((_SNAPSHOT_DIR / f"{name}.aux.json").read_text("UTF-8"))
        html = BeautifulSoup(
            (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
            "html.parser",
        )
        titles = _mod._collect_link_titles(html)  # noqa: SLF001

        assert set(aux["redirect_cache"]) == set(titles)
        api_titles = aux.get("api_titles")
        if api_titles is not None:
            assert set(api_titles) == set(titles)

        per_request = config._API_MAX_TITLES_PER_REQUEST  # noqa: SLF001
        assert len(aux["api_responses"]) == -(-len(titles) // per_request)

    @pytest.mark.parametrize("name", _parsoid_snapshot_names())
    def test_parsoid_math_has_recoverable_tex_source(self, name: str) -> None:
        """Parsoid snapshot math must carry TeX source the pipeline can lift.

        Wrong-form Parsoid captures can contain pure MathML with no alttext,
        data-mw extsrc, or TeX annotation. The converter then falls back to
        Unicode/text. Re-capture canonical Parsoid HTML with TeX source.
        """
        html = BeautifulSoup(
            (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
            "html.parser",
        )
        bad = [
            str(math)[:200]
            for math in html.find_all("math")
            if not _math_has_recoverable_tex_source(math)
        ]
        assert not bad, (
            f"{name}: {len(bad)} <math> element(s) lack recoverable TeX source "
            "(alttext, data-mw.body.extsrc, or application/x-tex annotation). "
            "Re-capture canonical Parsoid HTML with TeX source. "
            f"Sample: {bad[0]}"
        )


class TestFetchRedirectStatus:
    """Tests for _fetch_redirect_status function."""

    def _mock_session(self, response_data: dict[str, object]) -> object:
        """Build a mock aiohttp session returning a single response."""

        class MockResponse:
            """Mock aiohttp response with typed interface."""

            status = 200

            def __init__(self, data: dict[str, object]) -> None:
                """Store response data."""
                self._data = data

            @property
            def headers(self) -> dict[str, str]:
                """Return empty headers."""
                return {}

            async def json(self) -> dict[str, object]:
                """Return stored response data."""
                return self._data

            async def __aenter__(self) -> "MockResponse":
                """Return self as context manager."""
                return self

            async def __aexit__(self, *args: object) -> None:
                """No-op cleanup."""
                pass

        class MockGet:
            """Mock aiohttp get callable."""

            @staticmethod
            def __call__(url: object) -> MockResponse:
                """Return mock response."""
                return MockResponse(response_data)

        class MockSession:
            """Mock aiohttp ClientSession."""

            get = MockGet()

        return MockSession()

    def test_redirect_with_fragment(self) -> None:
        """Should classify a redirect with a section fragment."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [
                            {"from": "Page A", "to": "Page B", "tofragment": "sec"}
                        ],
                        "pages": [{"pageid": 2, "ns": 0, "title": "Page B"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Page A"]
            )
            assert result["Page A"] == _RedirectStatus(  # noqa: SLF001
                to="Page B", tofragment="sec", final_to="Page B"
            )

        anyio.run(run, backend="asyncio")

    def test_full_article(self) -> None:
        """Should classify a normal page as a non-redirect."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [],
                        "pages": [{"pageid": 1, "ns": 0, "title": "Page A"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Page A"]
            )
            assert result["Page A"] == _RedirectStatus(to="Page A")  # noqa: SLF001

        anyio.run(run, backend="asyncio")

    def test_missing_page(self) -> None:
        """Should report missing pages conservatively."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [],
                        "pages": [{"ns": 0, "title": "Page A", "missing": True}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Page A"]
            )
            assert result["Page A"] == _RedirectStatus(  # noqa: SLF001
                to="Page A", missing=True
            )

        anyio.run(run, backend="asyncio")

    def test_invalid_title_treated_as_missing(self) -> None:
        """Should treat invalid titles (e.g. namespace-only) as missing."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [],
                        "pages": [
                            {
                                "ns": 1,
                                "title": "Talk:",
                                "invalid": True,
                                "invalidreason": "The requested page title is empty.",
                            }
                        ],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Talk:"]
            )
            assert result["Talk:"] == _RedirectStatus(to="Talk:", missing=True)  # noqa: SLF001

        anyio.run(run, backend="asyncio")

    def test_lowercase_first_letter_redirect_matches_normalized_from(self) -> None:
        """Should canonicalize the sent title before matching redirects[].from.

        The API echoes the normalized (capitalized) title in redirects[].from,
        so a sent title like ``time series analysis`` must be canonicalized
        via query.normalized before it can match the redirect entry.
        """

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "normalized": [
                            {
                                "from": "time series analysis",
                                "to": "Time series analysis",
                            }
                        ],
                        "redirects": [
                            {"from": "Time series analysis", "to": "Time series"}
                        ],
                        "pages": [{"pageid": 3, "ns": 0, "title": "Time series"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["time series analysis"]
            )
            assert result["time series analysis"] == _RedirectStatus(  # noqa: SLF001
                to="Time series", final_to="Time series"
            )

        anyio.run(run, backend="asyncio")

    def test_normalized_non_redirect(self) -> None:
        """Should canonicalize a non-redirect title before page lookup."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "normalized": [{"from": "billion", "to": "Billion"}],
                        "redirects": [],
                        "pages": [{"pageid": 4, "ns": 0, "title": "Billion"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["billion"]
            )
            assert result["billion"] == _RedirectStatus(to="billion")  # noqa: SLF001

        anyio.run(run, backend="asyncio")

    def test_chain_redirect_final_target(self) -> None:
        """Should resolve the chain terminal distinct from the first hop."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [
                            {"from": "Page A", "to": "Page B"},
                            {"from": "Page B", "to": "Page C"},
                        ],
                        "pages": [{"pageid": 5, "ns": 0, "title": "Page C"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Page A"]
            )
            assert result["Page A"] == _RedirectStatus(  # noqa: SLF001
                to="Page B", final_to="Page C"
            )

        anyio.run(run, backend="asyncio")

    def test_batch_split_at_limit(self) -> None:
        """Should issue one request per batch of 50 titles."""

        titles = [f"Page {i}" for i in range(51)]
        request_count = 0
        sent_titles: list[str] = []

        class MockResponse:
            """Mock aiohttp response returning a query body."""

            status = 200

            def __init__(self, data: dict[str, object]) -> None:
                """Store response data."""
                self._data = data

            @property
            def headers(self) -> dict[str, str]:
                """Return empty headers."""
                return {}

            async def json(self) -> dict[str, object]:
                """Return stored response data."""
                return self._data

            async def __aenter__(self) -> "MockResponse":
                """Return self as context manager."""
                return self

            async def __aexit__(self, *args: object) -> None:
                """No-op cleanup."""
                pass

        class MockGet:
            """Mock aiohttp get callable."""

            @staticmethod
            def __call__(url: object) -> MockResponse:
                """Record request, return all titles as full articles."""
                nonlocal request_count, sent_titles
                request_count += 1
                batch = URL(str(url)).query.get("titles", "").split("|")
                sent_titles.extend(batch)
                return MockResponse(
                    {
                        "query": {
                            "redirects": [],
                            "pages": [
                                {"pageid": i, "ns": 0, "title": t}
                                for i, t in enumerate(batch, start=1)
                            ],
                        }
                    }
                )

        class MockSession:
            """Mock aiohttp ClientSession."""

            get = MockGet()

        async def run() -> None:
            """Run the async test body."""
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, MockSession()), titles
            )
            assert request_count == 2
            assert len(sent_titles) == 51
            assert len(result) == 51
            assert result["Page 0"].to == "Page 0"
            assert result["Page 50"].to == "Page 50"

        anyio.run(run, backend="asyncio")

    def test_sent_title_that_is_chain_intermediate(self) -> None:
        """Should classify a chain intermediate sent directly as a redirect."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [
                            {"from": "Page B", "to": "Page C"},
                            {"from": "Page A", "to": "Page B"},
                        ],
                        "pages": [{"pageid": 6, "ns": 0, "title": "Page C"}],
                    }
                }
            )
            result = await _mod._fetch_redirect_status(  # noqa: SLF001
                cast(ClientSession, session), ["Page A", "Page B"]
            )
            assert result["Page A"] == _RedirectStatus(  # noqa: SLF001
                to="Page B", final_to="Page C"
            )
            assert result["Page B"] == _RedirectStatus(  # noqa: SLF001
                to="Page C", final_to="Page C"
            )

        anyio.run(run, backend="asyncio")

    def test_missing_query_body_raises(self) -> None:
        """A response without a query body is an error, not 'all missing'."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session({"batchcomplete": True})
            with pytest.raises(ValueError, match=r"no query object"):
                await _mod._fetch_redirect_status(  # noqa: SLF001
                    cast(ClientSession, session), ["Page A"]
                )

        anyio.run(run, backend="asyncio")

    def test_absent_title_in_present_query_raises(self) -> None:
        """An absent title in a valid query is no answer, not a confirmed missing."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session({"query": {"redirects": [], "pages": []}})
            with pytest.raises(ValueError, match=r"no page or redirect entry"):
                await _mod._fetch_redirect_status(  # noqa: SLF001
                    cast(ClientSession, session), ["Page A"]
                )

        anyio.run(run, backend="asyncio")

    def test_partial_query_omitting_requested_title_raises(self) -> None:
        """A truncated/partial query that omits a title is no answer."""

        async def run() -> None:
            """Run the async test body."""
            session = self._mock_session(
                {
                    "query": {
                        "redirects": [],
                        "pages": [{"pageid": 1, "ns": 0, "title": "Other Page"}],
                    }
                }
            )
            with pytest.raises(ValueError, match=r"no page or redirect entry"):
                await _mod._fetch_redirect_status(  # noqa: SLF001
                    cast(ClientSession, session), ["Page A"]
                )

        anyio.run(run, backend="asyncio")
