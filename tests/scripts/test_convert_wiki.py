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
from scripts.convert_wiki.table_markdown import _reformat_table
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

"""Fourier transform snapshot name used by the pipeline-backed property test."""
_FOURIER_SNAPSHOT_NAME = "Fourier transform"


async def _convert_fixture(name: str, tmp: Path) -> str:
    """Convert a snapshot fixture through the pipeline once."""
    isolated_lang = tmp / "general" / "eng"
    await isolated_lang.mkdir(parents=True, exist_ok=True)

    shared_name_map = _load_snapshot_names_map()
    aux = json.loads((_SNAPSHOT_DIR / f"{name}.aux.json").read_text(encoding="UTF-8"))
    html = BeautifulSoup(
        (_SNAPSHOT_DIR / f"{name}.input.html").read_text(encoding="UTF-8"),
        "html.parser",
    )
    redirect_map = {
        k: _RedirectInfo(to=v["to"], tofragment=v.get("tofragment", ""))
        for k, v in aux["redirect_cache"].items()
    }
    names_map = shared_name_map | aux["name_map_overrides"]
    page_name = name[0].upper() + name[1:] if name else name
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
    return output


def _glued_display_math(output: str) -> list[str]:
    """Return display-math spans that abut non-whitespace text."""
    glued: list[str] = []
    for match in re.finditer(r"\$\$(.+?)\$\$", output, re.DOTALL):
        before = output[match.start() - 1] if match.start() else "\n"
        after = output[match.end()] if match.end() < len(output) else "\n"
        if (before.isspace() or before in "[|(") and (
            after.isspace() or after in "]|)"
        ):
            continue
        context = output[max(0, match.start() - 30) : match.end() + 30]
        glued.append(context)
    return glued


def _discover_snapshot_cases() -> list[str]:
    """Return slow snapshot fixture names."""
    return slow_snapshot_cases()


@pytest.mark.anyio
async def test_fourier_block_math_properties(tmp_path: PathLike[str]) -> None:
    """Pipeline-converted Fourier output keeps block/inline math properties."""
    output = await _convert_fixture(_FOURIER_SNAPSHOT_NAME, Path(tmp_path))
    assert not _glued_display_math(output)
    assert _categorize_block_math_blocks(output) == {
        "both": 308,
        "before_only": 50,
        "after_only": 3,
        "neither": 4,
    }
    assert len(re.findall(r"(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)", output)) > 0
    cleaned = re.sub(r"\$\$.+?\$\$", "", output)
    prev = None
    while prev != cleaned:
        prev = cleaned
        cleaned = re.sub(r"(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)", "", cleaned)
    assert "$" not in cleaned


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
