"""Tests for scripts.convert_wiki.record_snapshot_aux.

The recorder talks to the live Wikipedia and Commons APIs, so these tests point
the module at a temporary fixture directory and stub ``aiohttp.ClientSession.get``.
The real ``_resolve_redirects``, ``_resolve_image_metadata``, URL building, and
the recording session wrapper all run against canned response bodies.
"""

import json
import os
from os import PathLike
from pathlib import Path as PathlibPath

import aiohttp
import json5
import pytest
from aiohttp.typedefs import StrOrURL
from anyio import Path
from bs4 import BeautifulSoup
from yarl import URL

from scripts.convert_wiki import cli as cli_module
from scripts.convert_wiki import config as config_module
from scripts.convert_wiki import pipeline as pipeline_module
from scripts.convert_wiki import record_snapshot_aux as mod

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Uploaded filename the fixture image resolves to."""
_FILENAME = "Fourier spectrum.svg"

"""Minimal article body: one link and one archiveable image."""
_INPUT_HTML = f"""<meta charset="utf-8" />
<div id="mw-content-text">
  <p>See <a href="/wiki/Fourier_transform" title="Fourier transform">Fourier transform</a>.</p>
  <img src="//upload.wikimedia.org/wikipedia/commons/1/1a/{_FILENAME.replace(" ", "_")}" alt="" />
</div>
"""

"""Article body whose shape only the fixture record can describe."""
_SHAPED_INPUT_HTML = """<meta charset="utf-8" />
<div id="mw-content-text">
  <p>See <a href="./Different_Case_Article#Anchored">the anchor</a>.<sup class="reference"><a href="#cite_note-1">[1]</a></sup></p>
  <ol class="references"><li id="cite_note-1">A source.</li></ol>
</div>
"""

"""Article body with two link titles recorded in non-alphabetical order."""
_UNSORTED_INPUT_HTML = """<meta charset="utf-8" />
<div id="mw-content-text">
  <p>See <a href="/wiki/Zebra" title="Zebra">Zebra</a> and <a href="/wiki/Alpha" title="Alpha">Alpha</a>.</p>
</div>
"""

"""Starting point for the aux file, with every recorded field empty."""
_SKELETON_AUX: dict[str, object] = {
    "api_titles": [],
    "api_responses": [],
    "redirect_cache": {},
    "image_metadata": {},
    "name_map_overrides": {"Fourier transform": "fourier transform"},
}

"""Production name map, which the fixture directory normally symlinks to."""
_NAME_MAP = (
    PathlibPath(__file__).resolve(strict=True).parents[3]
    / "scripts"
    / "assets"
    / "convert_wiki.name_map.jsonc"
)


class _FakeResponse:
    """Minimal stand-in for an aiohttp response body."""

    method = "GET"
    status = 200
    closed = False

    def __init__(self, body: dict[str, object]) -> None:
        """Store the canned JSON body."""
        self._body = body

    async def json(self) -> dict[str, object]:
        """Return the canned body."""
        return self._body

    def raise_for_status(self) -> None:
        """Report no HTTP error."""

    def close(self) -> None:
        """Report the response as closed."""
        self.closed = True


def _body_for(url: URL) -> dict[str, object]:
    """Return the MediaWiki body a request for *url* would receive."""
    titles = url.query.get("titles", "")
    if url.query.get("iiprop"):
        return {
            "batchcomplete": True,
            "query": {
                "pages": [
                    {
                        "ns": 6,
                        "title": title,
                        "imageinfo": [
                            {
                                "extmetadata": {
                                    "ImageDescription": {"value": "A plotted spectrum."}
                                }
                            }
                        ],
                    }
                    for title in titles.split("|")
                ]
            },
        }
    return {
        "batchcomplete": True,
        "query": {
            "pages": [{"ns": 0, "title": title} for title in titles.split("|")],
            "redirects": [],
        },
    }


@pytest.fixture
def _fixture_dir(monkeypatch: pytest.MonkeyPatch, tmp_path: PathLike[str]) -> Path:
    """Point the recorder at a temp directory holding one minimal fixture."""
    root = PathlibPath(os.fspath(tmp_path))
    (root / "article.input.html").write_text(_INPUT_HTML, encoding="UTF-8")
    (root / "article.aux.json").write_text(json.dumps(_SKELETON_AUX), encoding="UTF-8")
    (root / "name_map.jsonc").symlink_to(_NAME_MAP)
    monkeypatch.setattr(mod, "_SNAPSHOT_DIR", root)
    return Path(tmp_path)


class _SilentResponse:
    """Response context that yields an empty MediaWiki body."""

    async def __aenter__(self) -> _FakeResponse:
        """Enter the response context."""
        return _FakeResponse({})

    async def __aexit__(self, *exc: object) -> None:
        """Leave the response context."""


class _SilentSession:
    """Stand-in for the recording session that captures no queried titles."""

    def get(self, url: object) -> _SilentResponse:
        """Answer a request without recording anything."""
        del url
        return _SilentResponse()


@pytest.fixture
def _requests(monkeypatch: pytest.MonkeyPatch) -> list[URL]:
    """Serve canned Wikipedia and Commons bodies, recording every request URL."""

    async def fake_request(
        self: aiohttp.ClientSession, method: str, url: StrOrURL, **kwargs: object
    ) -> _FakeResponse:
        """Answer one API request from a canned body.

        ``RetryClient`` calls ``ClientSession.request``, so patching it covers
        both the recording session and the plain Commons session.
        """
        del self, method, kwargs
        requested = URL(url)
        requests.append(requested)
        return _FakeResponse(_body_for(requested))

    requests: list[URL] = []
    monkeypatch.setattr(aiohttp.ClientSession, "request", fake_request)
    return requests


@pytest.mark.anyio
async def test_record_collects_titles_and_image_metadata(
    _fixture_dir: Path, _requests: list[URL]
) -> None:
    """A recorded fixture carries the queried titles and the Commons descriptions."""
    recorded = await mod._record("article")

    assert set(recorded["redirect_cache"]) == {"Fourier transform"}
    assert recorded["api_titles"] == ["Fourier transform"]
    assert recorded["image_metadata"] == {f"File:{_FILENAME}": "A plotted spectrum."}


@pytest.mark.anyio
async def test_record_preserves_name_map_overrides(
    _fixture_dir: Path, _requests: list[URL]
) -> None:
    """Hand-written name map overrides survive a re-record."""
    recorded = await mod._record("article")

    assert recorded["name_map_overrides"] == {"Fourier transform": "fourier transform"}


@pytest.mark.anyio
async def test_record_keeps_commons_bodies_out_of_api_responses(
    _fixture_dir: Path, _requests: list[URL]
) -> None:
    """Only the redirect batches are recorded, so the batch count invariant holds."""
    recorded = await mod._record("article")
    commons_host = str(config_module._COMMONS_HOST_URL.host)  # noqa: SLF001

    wiki_calls = [url for url in _requests if url.host != commons_host]
    assert len(recorded["api_responses"]) == len(wiki_calls)
    assert recorded["api_responses"] == [
        {
            "batchcomplete": True,
            "query": {
                "pages": [{"ns": 0, "title": "Fourier transform"}],
                "redirects": [],
            },
        }
    ]


@pytest.mark.anyio
async def test_expected_uses_recorded_image_metadata(_fixture_dir: Path) -> None:
    """Regenerating ``expected.md`` uses the recorded descriptions as alt text."""
    aux = {
        **_SKELETON_AUX,
        "redirect_cache": {
            "Fourier transform": {"to": "Fourier transform", "tofragment": ""}
        },
        "image_metadata": {f"File:{_FILENAME}": "A plotted spectrum."},
    }
    await (_fixture_dir / "article.aux.json").write_text(
        json.dumps(aux), encoding="UTF-8"
    )

    size = await mod._write_expected("article")

    output = await (_fixture_dir / "article.expected.md").read_text(encoding="UTF-8")
    assert size == len(output)
    assert "![A plotted spectrum.]" in output


@pytest.mark.anyio
async def test_recorded_titles_must_cover_the_input(
    _fixture_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A query that misses a collected title is refused, not written."""
    monkeypatch.setattr(mod._RecordingSession, "get", _SilentSession().get)  # noqa: SLF001

    with (
        pytest.warns(UserWarning, match=r"unanswered redirect titles \(1\):"),
        pytest.raises(RuntimeError, match="refusing to write a partial fixture"),
    ):
        await mod._record("article")


def test_two_session_builders_are_one() -> None:
    """Every API caller builds its session with the one factory."""
    assert pipeline_module._make_session is cli_module._make_session  # noqa: SLF001
    assert mod._make_session is pipeline_module._make_session  # noqa: SLF001


@pytest.mark.anyio
async def test_malformed_aux_names_the_fixture(_fixture_dir: Path) -> None:
    """A malformed fixture names itself instead of surfacing as a bare KeyError."""
    await (_fixture_dir / "article.aux.json").write_text(
        json.dumps({**_SKELETON_AUX, "image_metadata": []}), encoding="UTF-8"
    )

    with pytest.raises(ValueError, match=r"article\.aux\.json.*'image_metadata'"):
        mod._load_aux("article")


@pytest.mark.anyio
async def test_expected_passes_recorded_refs_through(
    _fixture_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A fixture recorded without refs regenerates without them."""
    aux = {**_SKELETON_AUX, "refs": False, "page_name": "Article (draft)"}
    await (_fixture_dir / "article.aux.json").write_text(
        json.dumps(aux), encoding="UTF-8"
    )
    captured: dict[str, object] = {}

    async def fake_run_pipeline(
        html: BeautifulSoup, **kwargs: object
    ) -> tuple[str, set[str]]:
        """Record the render options the recorder hands the pipeline."""
        del html
        captured.update(kwargs)
        return "", set()

    monkeypatch.setattr(mod, "run_pipeline", fake_run_pipeline)

    await mod._write_expected("article")

    assert captured["refs"] is False
    assert captured["page_name"] == "Article (draft)"


@pytest.mark.anyio
async def test_recorded_shape_regenerates_the_harness_output(
    _fixture_dir: Path, tmp_path: PathLike[str]
) -> None:
    """A refs-off fixture under a non-derived title regenerates what the harness renders."""
    root = PathlibPath(os.fspath(tmp_path))
    aux = {**_SKELETON_AUX, "refs": False, "page_name": "Different Case Article"}
    (root / "article.input.html").write_text(_SHAPED_INPUT_HTML, encoding="UTF-8")
    (root / "article.aux.json").write_text(json.dumps(aux), encoding="UTF-8")

    await mod._write_expected("article")
    output = await (_fixture_dir / "article.expected.md").read_text(encoding="UTF-8")

    assert "<sup>[" not in output
    assert "(#anchored)" in output
    assert "Different%20Case%20Article.md#anchored" not in output

    # The snapshot harness renders the same fixture from the same record.
    loaded = mod._load_aux("article")
    page_name, refs = mod._fixture_shape("article", loaded)
    wiki_dir = root / "harness" / "general"
    lang_dir = wiki_dir / "eng"
    lang_dir.mkdir(parents=True)
    with (root / "name_map.jsonc").open(encoding="UTF-8") as names_map_file:
        shared_names_map: dict[str, str] = json5.load(names_map_file)
    rendered, _ = await mod.run_pipeline(
        BeautifulSoup(_SHAPED_INPUT_HTML, "html.parser"),
        redirect_map={},
        image_metadata=loaded["image_metadata"],
        names_map=shared_names_map | loaded["name_map_overrides"],
        wiki_dir=wiki_dir,
        wiki_lang_dir=lang_dir,
        refs=refs,
        page_name=page_name,
    )
    assert rendered == output


@pytest.mark.anyio
async def test_record_preserves_fixture_shape(
    _fixture_dir: Path, _requests: list[URL]
) -> None:
    """Hand-written shape keys survive a re-record."""
    aux = {**_SKELETON_AUX, "refs": False, "page_name": "Article (draft)"}
    await (_fixture_dir / "article.aux.json").write_text(
        json.dumps(aux), encoding="UTF-8"
    )

    recorded = await mod._record("article")

    assert recorded["refs"] is False
    assert recorded["page_name"] == "Article (draft)"


@pytest.mark.parametrize(
    "with_api_titles", [True, False], ids=["with-api-titles", "without-api-titles"]
)
def test_cli_record_writes_committed_shape_atomically(
    _fixture_dir: Path,
    _requests: list[URL],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    with_api_titles: bool,
) -> None:
    """The CLI re-record writes the committed shape through a unique temp file."""
    root = PathlibPath(os.fspath(_fixture_dir))
    aux: dict[str, object] = {
        "api_responses": [],
        "redirect_cache": {
            "Zebra": {"to": "Zebra"},
            "Alpha": {"to": "Alpha"},
        },
        "image_metadata": {},
        "name_map_overrides": {"Fourier transform": "fourier transform"},
    }
    if with_api_titles:
        aux = {"api_titles": [], **aux}
    (root / "article.aux.json").write_text(json.dumps(aux), encoding="UTF-8")
    (root / "article.input.html").write_text(_UNSORTED_INPUT_HTML, encoding="UTF-8")

    temp_names: list[str] = []
    unique_temp_name = mod._unique_temp_name  # noqa: SLF001

    def spy_unique_temp_name(name: str) -> str:
        """Record the destination whose temporary name is requested."""
        temp_names.append(name)
        return unique_temp_name(name)

    written_paths: list[str] = []
    path_write_text = PathlibPath.write_text

    def spy_write_text(
        self: PathlibPath,
        data: str,
        encoding: str | None = None,
        errors: str | None = None,
        newline: str | None = None,
    ) -> int:
        """Record which paths the CLI writes text to."""
        written_paths.append(self.name)
        return path_write_text(
            self, data, encoding=encoding, errors=errors, newline=newline
        )

    monkeypatch.setattr(mod, "_unique_temp_name", spy_unique_temp_name)
    monkeypatch.setattr(PathlibPath, "write_text", spy_write_text)

    mod.main(["record", "article"])

    written = json.loads((root / "article.aux.json").read_text(encoding="UTF-8"))
    expected_keys = [
        "api_responses",
        "redirect_cache",
        "image_metadata",
        "name_map_overrides",
    ]
    if with_api_titles:
        expected_keys.insert(0, "api_titles")
    assert list(written) == expected_keys
    assert list(written["redirect_cache"]) == ["Alpha", "Zebra"]
    if with_api_titles:
        assert set(written["api_titles"]) == {"Alpha", "Zebra"}
    else:
        assert "api_titles" not in written

    out = capsys.readouterr().out
    assert "1 batches, 2 cache entries" in out
    if not with_api_titles:
        assert "titles" not in out
    assert temp_names == ["article.aux.json"]
    assert written_paths and all(path.endswith("~") for path in written_paths)
    leftovers = [entry.name for entry in root.iterdir() if entry.name.endswith("~")]
    assert not leftovers, leftovers
