"""Record or regenerate ``convert_wiki`` snapshot fixtures.

Two subcommands:

``record <name>``
    Query the live Wikipedia API for every link title of
    ``snapshots/<name>.input.html`` with a *cold* redirect cache, and the
    Commons API for the description of every image it references, then write
    ``api_titles``, ``api_responses``, ``redirect_cache``, and
    ``image_metadata`` into the snapshot aux fixture.  ``name_map_overrides``
    and the fixture's rendering shape are preserved.

``expected <name>``
    Regenerate ``snapshots/<name>.expected.md`` from the aux fixture without
    network access.

A fixture record can describe its own rendering shape: ``page_name`` overrides
the title its file name implies, and ``refs: false`` drops reference
citations.  Run ``record``, then ``expected``: the expected output is generated
from the aux data the recorder wrote.

Usage::

    uv run -m scripts.convert_wiki.record_snapshot_aux record "<name>"
    uv run -m scripts.convert_wiki.record_snapshot_aux expected "<name>"
"""

from __future__ import annotations

import argparse
import json
import tempfile
from collections.abc import MutableMapping, Sequence
from contextlib import AbstractAsyncContextManager
from pathlib import Path
from types import TracebackType
from typing import TYPE_CHECKING, NotRequired, TypedDict, cast

import json5
from aiohttp import ClientResponse
from asyncer import runnify
from bs4 import BeautifulSoup

from scripts.convert_wiki import api as _api
from scripts.convert_wiki.pipeline import _make_session, run_pipeline
from scripts.convert_wiki.types import _RedirectInfo
from scripts.convert_wiki.utils import _unique_temp_name

"""Public API of this module (empty: no symbols are exported)."""
__all__ = ()

if TYPE_CHECKING:
    from aiohttp_retry.types import ClientType
    from yarl import URL

"""Absolute path to the snapshot fixtures directory."""
_SNAPSHOT_DIR = (
    Path(__file__).resolve(strict=True).parents[2]
    / "tests"
    / "scripts"
    / "convert_wiki"
    / "snapshots"
)


class _RedirectEntry(TypedDict):
    """Serialized ``_RedirectInfo`` stored in a fixture's ``redirect_cache``."""

    to: str
    tofragment: str


class _AuxFixture(TypedDict):
    """Shape of a snapshot ``.aux.json`` fixture."""

    api_titles: NotRequired[list[str]]
    api_responses: list[dict[str, object]]
    redirect_cache: dict[str, _RedirectEntry]
    image_metadata: dict[str, str]
    name_map_overrides: dict[str, str]
    page_name: NotRequired[str]
    refs: NotRequired[bool]


class _CapturedResponse:
    """An entered response whose JSON body is recorded into *sink*."""

    def __init__(self, response: ClientResponse, sink: list[dict[str, object]]) -> None:
        """Store the entered response and the capture list."""
        self._response = response
        self._sink = sink

    @property
    def status(self) -> int:
        """Return the HTTP status of the entered response."""
        return self._response.status

    async def json(self) -> object:
        """Return the decoded body, capturing it on the way through."""
        data = await self._response.json()
        # aiohttp's ``json()`` is untyped (returns ``Any``); the body is the
        # MediaWiki API response whose shape ``_resolve_redirects`` parses.
        self._sink.append(cast("dict[str, object]", data))
        return data


class _RecordingResponse:
    """Capture the JSON body of a wrapped ``ClientResponse`` context manager."""

    def __init__(
        self,
        context: AbstractAsyncContextManager[ClientResponse],
        sink: list[dict[str, object]],
    ) -> None:
        """Store the wrapped context manager and the capture list."""
        self._context = context
        self._sink = sink

    async def __aenter__(self) -> _CapturedResponse:
        """Enter the wrapped context manager."""
        return _CapturedResponse(await self._context.__aenter__(), self._sink)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> bool | None:
        """Leave the wrapped context manager."""
        return await self._context.__aexit__(exc_type, exc, tb)


class _RecordingSession:
    """Wrap a client session, capturing redirect queries and their bodies."""

    def __init__(self, session: ClientType) -> None:
        """Store the wrapped session."""
        self._session = session
        self.title_chunks: list[str] = []
        self.responses: list[dict[str, object]] = []

    def get(self, url: URL) -> _RecordingResponse:
        """Capture the requested titles and wrap the response context."""
        self.title_chunks.extend(str(value) for value in url.query.getall("titles"))
        return _RecordingResponse(self._session.get(url), self.responses)


"""Fields whose aux value must be a JSON object mapping strings to strings."""
_AUX_STRING_MAPS = ("image_metadata", "name_map_overrides")


def _aux_path(name: str) -> Path:
    """Return the aux fixture path for snapshot *name*."""
    return _SNAPSHOT_DIR / f"{name}.aux.json"


def _write_text_atomic(path: Path, text: str) -> None:
    """Write *text* to *path* through a unique sibling temp file.

    The temporary file is replaced into place on success and unlinked on
    failure, so no ``~`` draft is left behind.
    """
    tmp_path = path.with_name(_unique_temp_name(path.name))
    try:
        tmp_path.write_text(text, encoding="UTF-8")
        tmp_path.replace(path)
    finally:
        tmp_path.unlink(missing_ok=True)


def _load_aux(name: str) -> _AuxFixture:
    """Load and validate the aux fixture for snapshot *name*.

    A malformed fixture names itself in the error instead of surfacing as a
    bare ``KeyError`` inside the recorder.
    """
    path = _aux_path(name)
    loaded = json.loads(path.read_text(encoding="UTF-8"))
    if not isinstance(loaded, dict):
        msg = f"{path}: expected a JSON object"
        raise ValueError(msg)
    for field in ("api_responses", "redirect_cache", *_AUX_STRING_MAPS):
        if field not in loaded:
            msg = f"{path}: missing required field {field!r}"
            raise ValueError(msg)
    batches = loaded["api_responses"]
    if not isinstance(batches, list) or not all(
        isinstance(batch, dict) for batch in batches
    ):
        msg = f"{path}: 'api_responses' must be a list of objects"
        raise ValueError(msg)
    for field in _AUX_STRING_MAPS:
        mapping = loaded[field]
        if not isinstance(mapping, dict) or not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in mapping.items()
        ):
            msg = f"{path}: {field!r} must map strings to strings"
            raise ValueError(msg)
    cache = loaded["redirect_cache"]
    if not isinstance(cache, dict):
        msg = f"{path}: 'redirect_cache' must be an object"
        raise ValueError(msg)
    for title, entry in cache.items():
        if not isinstance(entry, dict) or not isinstance(entry.get("to"), str):
            msg = f"{path}: redirect_cache[{title!r}] must carry a string 'to'"
            raise ValueError(msg)
        fragment = entry.get("tofragment")
        if fragment is not None and not isinstance(fragment, str):
            msg = f"{path}: redirect_cache[{title!r}].tofragment must be a string"
            raise ValueError(msg)
    page_name = loaded.get("page_name")
    if page_name is not None and not isinstance(page_name, str):
        msg = f"{path}: 'page_name' must be a string"
        raise ValueError(msg)
    refs = loaded.get("refs")
    if refs is not None and not isinstance(refs, bool):
        msg = f"{path}: 'refs' must be a boolean"
        raise ValueError(msg)
    # The fixture is a checked-in artifact of this recorder and every field the
    # recorder reads is checked above; the batches' inner MediaWiki shape is
    # validated by the snapshot and replay tests.
    return cast("_AuxFixture", loaded)


def _fixture_shape(name: str, aux: _AuxFixture) -> tuple[str, bool]:
    """Return the ``(page_name, refs)`` the fixture record *aux* renders with.

    This is the single definition of a fixture's rendering shape: the snapshot
    tests and the recorder both resolve it here, so a recorded shape drives
    regeneration and the test that reads it.
    """
    page_name = aux.get("page_name")
    refs = aux.get("refs")
    if page_name is None:
        page_name = name[0].upper() + name[1:] if name else name
    if refs is None:
        refs = True
    return page_name, refs


async def _record(name: str) -> _AuxFixture:
    """Query the live API and return the refreshed aux data for *name*."""
    aux = _load_aux(name)
    html = BeautifulSoup(
        (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
        "html.parser",
    )
    titles = _api._collect_link_titles(html)
    image_filenames = _api._collect_image_filenames(html)
    cache: MutableMapping[str, _RedirectInfo] = {}

    async with _make_session() as session:
        recorder = _RecordingSession(session)
        with tempfile.TemporaryDirectory() as tmp:
            await _api._resolve_redirects(
                cast("ClientType", recorder),
                titles,
                cache,
                cache_path=Path(tmp) / "redirect_cache.json",
            )
        # Image descriptions go through the plain session: recording their
        # bodies would break the ``api_responses`` batch invariant that
        # ``TestSnapshotAuxFixtures`` checks.
        image_metadata = await _api._resolve_image_metadata(
            cast("ClientType", session), image_filenames
        )

    api_titles = [
        title for chunk in recorder.title_chunks for title in chunk.split("|") if title
    ]
    if set(api_titles) != set(titles):
        msg = (
            f"{name}: recorded {len(set(api_titles))} queried titles but collected "
            f"{len(titles)}; refusing to write a partial fixture"
        )
        raise RuntimeError(msg)

    # Emit keys in committed-shape order; redirect_cache keys are sorted so
    # a re-record is byte-identical to the committed fixture.  api_titles is
    # included only when it was already part of the fixture (re-record keeps
    # the committed shape); a brand-new fixture gains it from the query.
    recorded = {}
    if "api_titles" in aux:
        recorded["api_titles"] = api_titles
    recorded["api_responses"] = recorder.responses
    recorded["redirect_cache"] = {
        title: {"to": info.to, "tofragment": info.tofragment}
        for title, info in sorted(cache.items())
    }
    recorded["image_metadata"] = image_metadata
    recorded["name_map_overrides"] = aux["name_map_overrides"]
    # A fixture that describes its own rendering shape keeps that shape.
    if "page_name" in aux:
        recorded["page_name"] = aux["page_name"]
    if "refs" in aux:
        recorded["refs"] = aux["refs"]
    return cast(_AuxFixture, recorded)


async def _write_expected(name: str) -> int:
    """Regenerate ``<name>.expected.md`` from the aux fixture; return its size."""
    aux = _load_aux(name)
    page_name, refs = _fixture_shape(name, aux)
    html = BeautifulSoup(
        (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
        "html.parser",
    )
    redirect_map = {
        title: _RedirectInfo(to=entry["to"], tofragment=entry.get("tofragment", ""))
        for title, entry in aux["redirect_cache"].items()
    }
    with (_SNAPSHOT_DIR / "name_map.jsonc").open(encoding="UTF-8") as names_map_file:
        shared_names_map: dict[str, str] = json5.load(names_map_file)
    names_map = shared_names_map | aux["name_map_overrides"]

    with tempfile.TemporaryDirectory() as tmp:
        wiki_dir = Path(tmp) / "general"
        lang_dir = wiki_dir / "eng"
        lang_dir.mkdir(parents=True)
        output, _ = await run_pipeline(
            html,
            redirect_map=redirect_map,
            image_metadata=aux["image_metadata"],
            names_map=names_map,
            wiki_dir=wiki_dir,
            wiki_lang_dir=lang_dir,
            refs=refs,
            page_name=page_name,
        )

    expected_path = _SNAPSHOT_DIR / f"{name}.expected.md"
    _write_text_atomic(expected_path, output)
    return len(output)


def main(argv: Sequence[str] | None = None) -> None:
    """Run the requested subcommand."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("record", "expected"))
    parser.add_argument("name", help="Snapshot name, e.g. 'Fourier transform'")
    args = parser.parse_args(argv)

    if args.command == "record":
        data = runnify(_record)(args.name)
        _write_text_atomic(
            _aux_path(args.name),
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        )
        api_titles = data.get("api_titles")
        titles = f"{len(api_titles)} titles, " if api_titles is not None else ""
        print(
            f"{args.name}: {titles}"
            f"{len(data['api_responses'])} batches, "
            f"{len(data['redirect_cache'])} cache entries"
        )
        return

    size = runnify(_write_expected)(args.name)
    print(f"{args.name}: expected.md written ({size} chars)")


def __main__() -> None:
    """Run the CLI entry point."""
    main()


if __name__ == "__main__":
    __main__()
