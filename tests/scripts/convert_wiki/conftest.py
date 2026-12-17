"""Shared fixtures and snapshot helpers for convert_wiki tests."""

import json
import os
import re
import subprocess
from collections.abc import Mapping
from pathlib import Path as PathlibPath

import json5
import pytest
from anyio import Path, run_process

from scripts.convert_wiki import config
from scripts.convert_wiki.types import _RedirectInfo
from scripts.convert_wiki.utils import _fix_name_maybe, _fix_stem

"""Public API of this conftest (empty: no symbols are exported)."""
__all__ = ()

"""Absolute path to the snapshot test fixtures directory."""
snapshot_dir = PathlibPath(__file__).resolve(strict=True).with_name("snapshots")

"""Absolute path to the repository root (markdownlint invocation cwd)."""
repo_root = PathlibPath(__file__).resolve(strict=True).parents[3]

"""Process-local cache for the parsed snapshot name map."""
_snapshot_names_map_cache: dict[str, str] | None = None


def load_snapshot_names_map() -> dict[str, str]:
    """Load the shared snapshot name map (symlink to production JSONC).

    The production map is large JSONC and parsing it dominates snapshot test
    setup; cache the parsed mapping for the process. Callers must not mutate
    the returned mapping.
    """
    global _snapshot_names_map_cache
    if _snapshot_names_map_cache is None:
        path = snapshot_dir / "name_map.jsonc"
        with path.open(encoding="UTF-8") as names_map_file:
            loaded = json5.load(names_map_file)
        if not isinstance(loaded, dict):
            msg = f"snapshot name map must contain a JSON object: {path}"
            raise TypeError(msg)
        _snapshot_names_map_cache = loaded
    return _snapshot_names_map_cache


def categorize_block_math_blocks(output: str) -> dict[str, int]:
    """Count block math paragraph affiliation categories in converter output."""
    counts: dict[str, int] = {
        "both": 0,
        "before_only": 0,
        "after_only": 0,
        "neither": 0,
    }
    for line in output.splitlines():
        for match in re.finditer(r"\$\$(.+?)\$\$", line):
            before = line[: match.start()]
            after = line[match.end() :]
            has_before = bool(before.strip())
            has_after = bool(after.strip())
            if has_before and has_after:
                counts["both"] += 1
            elif has_before and not has_after:
                counts["before_only"] += 1
            elif not has_before and has_after:
                counts["after_only"] += 1
            else:
                counts["neither"] += 1
    return counts


def markdownlint_payload(output: str) -> str:
    """Return the converted text as the markdownlint payload."""
    return output


async def assert_markdownlint_clean(output: str, tmp: Path) -> None:
    """Assert generated ``output`` is markdownlint-clean."""
    out_path = tmp / "lint.md"
    config_path = tmp / ".markdownlint.jsonc"
    await out_path.write_text(markdownlint_payload(output), encoding="UTF-8")
    await config_path.write_text(
        json.dumps({"extends": os.fspath(snapshot_dir / ".markdownlint.jsonc")}),
        encoding="UTF-8",
    )
    proc = await run_process(
        ["bun", "x", "markdownlint-cli2", "--no-globs", os.fspath(out_path)],
        cwd=os.fspath(repo_root),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    assert proc.returncode == 0, (
        f"converter output failed markdownlint:\n"
        f"{proc.stdout.decode()}{proc.stderr.decode()}"
    )


async def assert_redirect_symlinks(
    *,
    tmp: Path,
    isolated_lang: Path,
    redirect_map: Mapping[str, _RedirectInfo],
    link_titles: set[str],
    names_map: Mapping[str, str],
) -> None:
    """Assert the converter created exactly the redirect symlinks the aux implies."""
    expected: dict[str, str] = {}
    for title, info in redirect_map.items():
        if title not in link_titles:
            continue
        if info.to == title and not info.tofragment:
            continue
        if any(
            info.to.startswith(prefix) for prefix in config._PRESERVED_PAGE_PREFIXES
        ):
            continue
        from_name = _fix_stem(
            _fix_name_maybe(title, replace_underscores=True, names_map=names_map)
        )
        to_name = _fix_stem(
            _fix_name_maybe(info.to, replace_underscores=True, names_map=names_map)
        )
        if from_name.casefold() != to_name.casefold():
            expected[f"{from_name}.md"] = f"{to_name}.md"

    actual: dict[str, str] = {}
    async for entry in isolated_lang.iterdir():
        if await entry.is_symlink():
            actual[entry.name] = str(await entry.readlink())
    assert actual == expected

    mirror_dir = tmp / "general"
    mirrors: dict[str, str] = {}
    async for entry in mirror_dir.iterdir():
        if await entry.is_symlink():
            mirrors[entry.name] = str(await entry.readlink())
    assert set(mirrors) == set(expected)
    for name, target in mirrors.items():
        assert target == f"eng/{name}"


@pytest.fixture(autouse=True)
def _patch_reload_names_map(monkeypatch: pytest.MonkeyPatch) -> None:
    """Mock _reload_names_map to a no-op across all reprocess tests.

    apply_reprocess_plan imports _reload_names_map into
    scripts.convert_wiki.reprocess.apply, so the patch must name that binding.
    Without it, each reload reads the 491KB real JSONC from disk (~1.4s per
    call, ~25s across 18 call sites) and overwrites config._NAMES_MAP mid-test.
    """
    monkeypatch.setattr(
        "scripts.convert_wiki.reprocess.apply._reload_names_map",
        lambda *args, **kwargs: None,
    )


@pytest.fixture(autouse=True)
def _isolate_convert_wiki_paths(
    monkeypatch: pytest.MonkeyPatch, tmp_path: PathlibPath
) -> None:
    """Redirect convert_wiki write targets to tmp_path.

    Tests that forget to pass explicit dirs/cache paths must not write into
    the real ``general/`` tree or ``scripts/assets``.  Read-only inputs
    (``_DATA_DIRECTORY``, ``_ARCHIVES_COMMONS_*``) keep their real defaults so
    snapshot rendering sees the real archive index and name-map data.
    """
    wiki_dir = tmp_path / "wiki-default"
    lang_dir = wiki_dir / "eng"

    monkeypatch.setattr(config, "_CONVERTED_WIKI_DIRECTORY", wiki_dir)
    monkeypatch.setattr(config, "_CONVERTED_WIKI_LANGUAGE_DIRECTORY", lang_dir)
    monkeypatch.setattr(
        config,
        "_REDIRECT_CACHE_PATH",
        tmp_path / f"{config._NAMES_MAP_NAME}.redirect_cache.json",
    )
    wiki_dir.mkdir(parents=True, exist_ok=True)
    lang_dir.mkdir(parents=True, exist_ok=True)
