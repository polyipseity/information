"""Load, merge, and persist the Wikipedia title rename map."""

import json
from collections.abc import Mapping, Sequence
from contextlib import suppress
from dataclasses import dataclass
from os import PathLike

from anyio import Path, to_thread

from . import config as _cfg
from .utils import _unique_temp_name

"""Exported names from this module."""
__all__ = ()


@dataclass(frozen=True)
class _MappingKeyChanges:
    """Keys added or changed between two name maps.

    Removals are not represented: the merge/reprocess flow only adds or
    overrides entries and never deletes a key from the base map.
    """

    added: tuple[str, ...]
    changed: tuple[str, ...]


def _merge_names_maps(*maps: Mapping[str, str]) -> dict[str, str]:
    """Merge name maps left-to-right; later entries override earlier ones."""
    merged: dict[str, str] = {}
    for names_map in maps:
        merged.update(names_map)
    return merged


def _pairs_to_map(pairs: Sequence[tuple[str, str]]) -> dict[str, str]:
    """Convert CLI ``--mapping TITLE STEM`` pairs to a name map."""
    mappings: dict[str, str] = {}
    for title, stem in pairs:
        if title in mappings:
            msg = f"duplicate mapping for {title!r}"
            raise ValueError(msg)
        mappings[title] = stem
    return mappings


def _new_mapping_keys(
    base: Mapping[str, str],
    effective: Mapping[str, str],
) -> _MappingKeyChanges:
    """Return keys added or changed between *base* and *effective*.

    A key present in *effective* but absent from *base* is added. A key
    present in both with a different value is changed. Removals are not
    representable because this flow never deletes keys.
    """
    added: list[str] = []
    changed: list[str] = []
    for key, value in effective.items():
        if key not in base:
            added.append(key)
        elif base[key] != value:
            changed.append(key)
    return _MappingKeyChanges(added=tuple(added), changed=tuple(changed))


def _encode_names_map(names_map: Mapping[str, str]) -> str:
    """Serialise *names_map* as the sorted, prettier-compatible JSONC text."""
    payload = json.dumps(dict(names_map), ensure_ascii=False, indent=2, sort_keys=True)
    if names_map and payload.endswith("\n}"):
        # Prettier formats ``.jsonc`` with ``trailingComma: "all"``, so the last
        # entry needs a comma that ``json.dumps`` never writes.  ``json5.load``,
        # the parser that reads this file, accepts it.
        closing = "\n}"
        payload = f"{payload.removesuffix(closing)},{closing}"
    return f"{payload}\n"


def _write_names_map(path: PathLike[str], names_map: Mapping[str, str]) -> None:
    """Encode *names_map* and write it to *path*; runs in a worker thread."""
    with open(path, "w", encoding="UTF-8") as f:
        f.write(_encode_names_map(names_map))


async def _save_names_map(
    names_map: Mapping[str, str],
    *,
    path: PathLike[str] | None = None,
) -> None:
    """Atomically persist the name map as sorted JSONC-compatible JSON.

    The encode and the write run in a worker thread, so a batch query in
    flight keeps progressing while the map is written.
    """
    resolved_path = Path(
        path
        if path is not None
        else _cfg._DATA_DIRECTORY / f"{_cfg._NAMES_MAP_NAME}.name_map.jsonc"
    )
    tmp = resolved_path.with_name(_unique_temp_name(resolved_path.name))
    try:
        await to_thread.run_sync(_write_names_map, tmp, names_map)
        await tmp.replace(resolved_path)
    except BaseException:
        with suppress(FileNotFoundError):
            await tmp.unlink()
        raise


def _reload_names_map(name_map_path: PathLike[str] | None = None) -> None:
    """Reload the module-level name map from disk.

    Loads *name_map_path* when given, otherwise the configured default.
    """
    _cfg._NAMES_MAP = _cfg._load_names_map(name_map_path)
