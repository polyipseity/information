"""Tests for scripts.convert_wiki.name_map_io."""

import json
import os
import threading
from os import PathLike
from pathlib import Path as PathlibPath

import pytest
from anyio import Path as AnyioPath

from scripts.convert_wiki import config as cfg
from scripts.convert_wiki import name_map_io as _name_map_io
from scripts.convert_wiki.cli import _load_mapping_file
from scripts.convert_wiki.name_map_io import (
    _MappingKeyChanges,
    _merge_names_maps,
    _new_mapping_keys,
    _pairs_to_map,
    _reload_names_map,
    _save_names_map,
)

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestMergeNamesMaps:
    """Tests for _merge_names_maps."""

    def test_later_maps_override(self) -> None:
        """Later maps should override earlier keys."""
        merged = _merge_names_maps({"A": "a"}, {"A": "b"})
        assert merged == {"A": "b"}

    def test_new_mapping_keys(self) -> None:
        """Changed and new keys should be reported separately."""
        keys = _new_mapping_keys(
            {"Modern physics": "modern physics"},
            {"Modern physics": "Modern physics", "Foo": "foo"},
        )
        assert keys == _MappingKeyChanges(
            added=("Foo",),
            changed=("Modern physics",),
        )


class TestPairsToMap:
    """Tests for _pairs_to_map."""

    def test_converts_pairs(self) -> None:
        """Pairs should become a title-to-stem map."""
        mappings = _pairs_to_map(
            (("Modern physics", "Modern physics"), ("modern physics", "Modern physics"))
        )
        assert mappings == {
            "Modern physics": "Modern physics",
            "modern physics": "Modern physics",
        }

    def test_repeated_mapping_title_is_rejected(self) -> None:
        """A repeated title is ambiguous, so it must not be resolved silently."""
        with pytest.raises(ValueError, match="duplicate mapping for 'A'"):
            _pairs_to_map((("A", "x"), ("A", "y")))


def test_nested_mapping_value_is_rejected(tmp_path: PathLike[str]) -> None:
    """A non-string value is not a rename and must not be stringified."""
    sync_path = PathlibPath(os.fspath(tmp_path)) / "m.json"
    path = AnyioPath(tmp_path) / "m.json"

    sync_path.write_text('{"A": {"b": 1}}', encoding="UTF-8")
    with pytest.raises(TypeError, match="'A' must map to a string"):
        _load_mapping_file(path)

    sync_path.write_text('{"A": ["x"]}', encoding="UTF-8")
    with pytest.raises(TypeError, match="'A' must map to a string"):
        _load_mapping_file(path)


class TestSaveNamesMap:
    """Tests for _save_names_map."""

    @pytest.mark.anyio
    async def test_round_trip(self, tmp_path: PathLike[str]) -> None:
        """Saved maps should be readable from disk."""
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        await _save_names_map({"A": "a"}, path=path)
        text = await path.read_text(encoding="UTF-8")
        assert '"A": "a"' in text

    @pytest.mark.anyio
    async def test_trailing_comma_matches_prettier(
        self, tmp_path: PathLike[str]
    ) -> None:
        """The last entry needs a trailing comma.

        ``.jsonc`` is formatted with prettier's ``trailingComma: "all"``, which
        ``json.dumps`` never writes, so an uncommitted comma fails
        ``bun run check:prettier`` on the checked-in map.
        """
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        await _save_names_map({"A": "a", "B": "b"}, path=path)
        text = await path.read_text(encoding="UTF-8")
        assert text.endswith(",\n}\n")

    @pytest.mark.anyio
    async def test_empty_map_gains_no_comma(self, tmp_path: PathLike[str]) -> None:
        """An empty map stays a brace pair."""
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        await _save_names_map({}, path=path)
        assert await path.read_text(encoding="UTF-8") == "{}\n"

    @pytest.mark.anyio
    async def test_trailing_comma_still_loads(self, tmp_path: PathLike[str]) -> None:
        """The comma must remain parseable by the json5 loader that reads it."""
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        await _save_names_map({"A": "a", "B": "b"}, path=path)
        assert cfg._load_names_map(path) == {"A": "a", "B": "b"}

    @pytest.mark.anyio
    async def test_encodes_off_the_event_loop(
        self, tmp_path: PathLike[str], monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Encoding runs in a worker thread, so the loop is never stalled."""
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        loop_thread = threading.get_ident()
        encode_threads: list[int] = []
        real_dumps = json.dumps

        def recording_dumps(
            obj: object,
            *,
            ensure_ascii: bool = True,
            indent: int | str | None = None,
            sort_keys: bool = False,
        ) -> str:
            """Record the thread that encodes the map, then encode it."""
            encode_threads.append(threading.get_ident())
            return real_dumps(
                obj, ensure_ascii=ensure_ascii, indent=indent, sort_keys=sort_keys
            )

        monkeypatch.setattr(_name_map_io.json, "dumps", recording_dumps)
        await _save_names_map({"A": "a"}, path=path)

        assert encode_threads
        assert encode_threads[0] != loop_thread
        assert cfg._load_names_map(path) == {"A": "a"}

    @pytest.mark.anyio
    async def test_reload_updates_module_map(
        self,
        tmp_path: PathLike[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Reload should refresh the module-level map."""
        path = AnyioPath(tmp_path) / "map.name_map.jsonc"
        await _save_names_map({"Reload": "reload"}, path=path)
        monkeypatch.setattr(cfg, "_NAMES_MAP", {"Old": "old"})
        monkeypatch.setattr(
            cfg,
            "_load_names_map",
            lambda name_map_path=None: {"Reload": "reload"},
        )
        _reload_names_map()
        assert cfg._NAMES_MAP == {"Reload": "reload"}
