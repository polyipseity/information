"""Shared fixtures for convert_wiki tests."""

import pytest

"""Public API of this conftest (empty: no symbols are exported)."""
__all__ = ()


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
        lambda: None,
    )
