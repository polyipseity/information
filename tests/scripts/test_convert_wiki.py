"""Tests for scripts/convert_wiki.py.

These tests cover the pure functions and module-level constants that are
testable without HTTP requests or clipboard access.
"""

import json
import re
from os import PathLike

import pytest
from anyio import Path
from bs4 import BeautifulSoup

from scripts.convert_wiki.api import _collect_link_titles
from scripts.convert_wiki.pipeline import run_pipeline
from scripts.convert_wiki.table import _reformat_table
from scripts.convert_wiki.types import _RedirectInfo
from tests.scripts.convert_wiki.conftest import (
    assert_markdownlint_clean as _assert_markdownlint_clean,
)
from tests.scripts.convert_wiki.conftest import (
    assert_redirect_symlinks as _assert_redirect_symlinks,
)
from tests.scripts.convert_wiki.conftest import (
    categorize_block_math_blocks as _categorize_block_math_blocks,
)
from tests.scripts.convert_wiki.conftest import (
    load_snapshot_names_map as _load_snapshot_names_map,
)
from tests.scripts.convert_wiki.conftest import (
    snapshot_dir as _SNAPSHOT_DIR,
)
from tests.scripts.convert_wiki.test_snapshot_cases import slow_snapshot_cases

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Fourier transform snapshot name used by TestBlockMathCategoryBreakdown
and TestInlineMathIndependence to read expected output directly."""
_FOURIER_SNAPSHOT_NAME = "Fourier transform"


def _discover_snapshot_cases() -> list[str]:
    """Return slow snapshot fixture names."""
    return slow_snapshot_cases()


class TestWikiHtmlToPlaintextSnapshot:
    """Snapshot tests for the core wiki_html_to_plaintext function.

    Each pair of ``<name>.input.html`` and ``<name>.expected.md`` files in the
    ``snapshots/`` directory defines one parametrized test case.
    """

    @pytest.mark.anyio
    @pytest.mark.parametrize(
        "name",
        _discover_snapshot_cases(),
    )
    async def test_snapshot(self, name: str, tmp_path: PathLike[str]) -> None:
        """Verify that converting *name*.input.html matches *name*.expected.md.

        Uses ``run_pipeline`` with overridden data to avoid HTTP requests,
        filesystem access, and manual post-processing.
        """
        tmp = Path(tmp_path)
        isolated_lang = tmp / "general" / "eng"
        await isolated_lang.mkdir(parents=True)

        # Load shared name_map and per-test auxiliary data.
        shared_name_map = _load_snapshot_names_map()
        aux_path = _SNAPSHOT_DIR / f"{name}.aux.json"
        aux = json.loads(aux_path.read_text(encoding="UTF-8"))

        input_path = _SNAPSHOT_DIR / f"{name}.input.html"
        expected_path = _SNAPSHOT_DIR / f"{name}.expected.md"

        # Read fixture files
        html_text = input_path.read_text(encoding="UTF-8")
        expected = expected_path.read_text(encoding="UTF-8").lstrip()

        # Parse HTML
        html = BeautifulSoup(html_text, "html.parser")

        # Collect the anchors before conversion: ``run_pipeline`` mutates the tree.
        link_titles = _collect_link_titles(html)

        # Load pre-computed data from aux instead of hitting the live API.
        redirect_map = {
            k: _RedirectInfo(to=v["to"], tofragment=v.get("tofragment", ""))
            for k, v in aux["redirect_cache"].items()
        }

        # Build the name_map: start with the shared baseline, then apply
        # per-test overrides (for titles not in the global name_map).
        names_map = shared_name_map | aux["name_map_overrides"]

        # Derive page name from snapshot name for same-page link detection.
        page_name = name[0].upper() + name[1:] if name else name

        # run_pipeline handles all post-processing (nbsp→space, hair→&hairsp;, strip).
        output, _ = await run_pipeline(
            html,
            redirect_map=redirect_map,
            image_metadata=aux["image_metadata"],
            names_map=names_map,
            wiki_dir=tmp / "general",
            wiki_lang_dir=isolated_lang,
            refs=True,
            page_name=page_name,
        )

        assert output == expected
        # The linter harness reflows tables; pipeline output must already be a
        # fixed point so that reflow cannot silently repair a malformed table.
        assert _reformat_table(output) == output
        await _assert_markdownlint_clean(output, tmp)
        await _assert_redirect_symlinks(
            tmp=tmp,
            isolated_lang=isolated_lang,
            redirect_map=redirect_map,
            link_titles=link_titles,
            names_map=names_map,
        )


class TestBlockMathCategoryBreakdown:
    """Verify block math paragraph affiliation category counts in a real article.

    Uses the "Fourier transform" snapshot fixture as a regression baseline
    for the distribution of BOTH, BEFORE_ONLY, AFTER_ONLY, and NEITHER
    categories.
    """

    _SNAPSHOT_NAME = "Fourier transform"

    @staticmethod
    def _get_expected_output() -> str:
        """Read the Fourier transform expected output (no pipeline needed)."""
        expected_path = _SNAPSHOT_DIR / f"{_FOURIER_SNAPSHOT_NAME}.expected.md"
        return expected_path.read_text(encoding="UTF-8").lstrip()

    @staticmethod
    def _run_and_categorize() -> dict[str, int]:
        """Categorize block math in the Fourier transform expected output."""
        return _categorize_block_math_blocks(
            TestBlockMathCategoryBreakdown._get_expected_output()
        )

    @staticmethod
    def _assert_counts(counts: dict[str, int], **expected: int) -> None:
        """Assert that *counts* match all specified *expected* categories."""
        for category, expected_value in expected.items():
            actual = counts.get(category, 0)
            assert actual == expected_value, (
                f"Category {category!r}: expected {expected_value}, got {actual}"
            )

    def test_category_counts(self) -> None:
        """All four categories should have nonzero counts."""
        counts = self._run_and_categorize()
        for category in ("both", "before_only", "after_only", "neither"):
            assert counts.get(category, 0) > 0, (
                f"Category {category!r}: expected > 0, got {counts.get(category, 0)}"
            )


class TestInlineMathIndependence:
    """Verify inline math is correctly delimited and has no orphaned ``$`` signs.

    Uses the "Fourier transform" snapshot fixture as a regression baseline
    for inline math count and delimiter hygiene.
    """

    _SNAPSHOT_NAME = "Fourier transform"

    @staticmethod
    def _count_inline_math_blocks(output: str) -> int:
        """Count ``$...$`` inline math blocks (excluding ``$$...$$`` block math)."""
        return len(re.findall(r"(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)", output))

    @staticmethod
    def _has_orphaned_dollar_signs(output: str) -> bool:
        """Return ``True`` if any ``$`` is not part of a valid math delimiter pair.

        Strips all ``$$...$$`` blocks and ``$...$`` pairs, then checks
        whether any ``$`` characters remain.
        """
        # Remove block math $$...$$
        cleaned = re.sub(r"\$\$.+?\$\$", "", output)
        # Iteratively remove inline math $...$ pairs
        prev = None
        while prev != cleaned:
            prev = cleaned
            cleaned = re.sub(r"(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)", "", cleaned)
        return "$" in cleaned

    @staticmethod
    def _get_expected_output() -> str:
        """Read the Fourier transform expected output (no pipeline needed)."""
        expected_path = _SNAPSHOT_DIR / f"{_FOURIER_SNAPSHOT_NAME}.expected.md"
        return expected_path.read_text(encoding="UTF-8").lstrip()

    def test_inline_math_count(self) -> None:
        """The Fourier transform article should have nonzero inline math blocks."""
        output = self._get_expected_output()
        count = self._count_inline_math_blocks(output)
        assert count > 0, f"Expected > 0 inline math blocks, got {count}"

    def test_no_orphaned_dollar_signs(self) -> None:
        """Every ``$`` in the output should be part of a valid math delimiter pair."""
        output = self._get_expected_output()
        assert not self._has_orphaned_dollar_signs(output), (
            "Output contains $ signs not paired as $$...$$ or $...$"
        )
