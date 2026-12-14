"""Tests for scripts/convert_wiki/config.py.

These tests cover the module-level constants and configuration helpers.
"""

import json
import os
from os import PathLike
from pathlib import Path as PathlibPath

import pytest

from scripts.convert_wiki import config as _mod

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


class TestConstants:
    """Tests for module-level constants."""

    def test_no_empty_name_prefix_policy(self) -> None:
        """A permanently empty set is not a configuration surface."""
        assert not hasattr(_mod, "_IGNORED_NAME_PREFIXES")

    def test_name_map_loaded(self, tmp_path: PathLike[str]) -> None:
        """_load_names_map should return a non-empty dict from JSONC only."""
        small_map = {"Test key": "test value"}
        map_path = PathlibPath(os.fspath(tmp_path)) / "small.name_map.jsonc"
        map_path.write_text(json.dumps(small_map), encoding="UTF-8")
        result = _mod._load_names_map(map_path)  # noqa: SLF001
        assert isinstance(result, dict)
        assert result == small_map

    def test_load_names_map_from_custom_path(self, tmp_path: PathLike[str]) -> None:
        """_load_names_map should load only from the given JSONC path."""
        custom_map = {"Foo": "foo", "Bar baz": "bar baz"}
        map_path = PathlibPath(os.fspath(tmp_path)) / "custom.name_map.jsonc"
        map_path.write_text(
            json.dumps(custom_map, ensure_ascii=False, indent=2) + "\n",
            encoding="UTF-8",
        )
        result = _mod._load_names_map(map_path)  # noqa: SLF001
        assert result == custom_map

    def test_names_map_exists(self) -> None:
        """_NAMES_MAP should be a dict loaded from the JSONC name map."""
        assert isinstance(_mod._NAMES_MAP, dict)  # noqa: SLF001

    def test_missing_names_map_names_the_repair(self, tmp_path: PathLike[str]) -> None:
        """A missing name map must name the path and the command that creates it."""
        missing = PathlibPath(os.fspath(tmp_path)) / "absent.jsonc"
        with pytest.raises(RuntimeError, match=r"convert_wiki\.name_map\.jsonc") as exc:
            _mod._load_names_map(missing)  # noqa: SLF001
        message = str(exc.value)
        assert str(missing) in message
        assert "uv run -m scripts.convert_wiki --reprocess" in message
