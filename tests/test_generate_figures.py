"""Check the text output of every ``generate_figures.py`` in the curriculum.

Each course keeps one generator under its ``attachments/`` directory, and every
one of them ends by normalising the text it writes: no line keeps a trailing
space or tab, and the file ends in exactly one newline. That is what the
``trailing-whitespace`` and ``end-of-file-fixer`` hooks would otherwise fix on
every commit. The properties are identical for all of them, so the module
discovers the generators rather than naming them, and a new one needs no test
edit at all.
"""

from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

"""Repository root, one level above this test module."""
REPO_ROOT = Path(__file__).resolve().parent.parent

"""Every generator in the tree, found by the directory that holds it."""
GENERATORS = tuple(
    sorted((REPO_ROOT / "special").rglob("attachments/generate_figures.py"))
)

"""Public API of this module (empty: pytest collects the checks)."""
__all__ = ()


def _load(path: Path) -> ModuleType:
    """Import a generator by file path, under a name derived from that path."""
    name = "figure_generator_" + hashlib.sha1(str(path).encode()).hexdigest()[:12]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _generator_id(path: Path) -> str:
    """Name a generator by the course directory whose ``attachments`` hold it."""
    return path.parent.parent.relative_to(REPO_ROOT / "special").as_posix()


@pytest.fixture(params=GENERATORS, ids=_generator_id)
def normalise(request: pytest.FixtureRequest):
    """Return the discovered generator's text normaliser."""
    return _load(request.param)._normalise_text_output  # noqa: SLF001


def test_discovery_finds_a_generator() -> None:
    """The glob reaches the scripts the courses ship."""
    assert GENERATORS
    for path in GENERATORS:
        assert path.parent.name == "attachments"


def test_adds_the_missing_newline(normalise) -> None:
    """A drawing with no trailing newline gets exactly one."""
    assert normalise("<svg/>") == "<svg/>\n"


def test_leaves_one_newline_alone(normalise) -> None:
    """A drawing that is already correct is returned unchanged."""
    assert normalise("<svg/>\n") == "<svg/>\n"


def test_collapses_several_newlines(normalise) -> None:
    """A blank tail of any length comes down to one newline."""
    assert normalise("<svg/>\n\n") == "<svg/>\n"
    assert normalise("<svg/>\n\n\n\n") == "<svg/>\n"
    assert normalise("<svg/>\r\n\r\n") == "<svg/>\n"


def test_drops_whitespace_after_the_last_newline(normalise) -> None:
    """Whitespace sitting on the lines after the last newline goes with them."""
    assert normalise("<svg/>\n  \n\t\n") == "<svg/>\n"


def test_strips_trailing_whitespace_from_every_line(normalise) -> None:
    """A line ending in spaces or a tab loses them, and the newline stays."""
    svg = '<svg>\n  <path d="M 0 0 " />   \n  <path d="M 1 1\t"/>\t\n</svg>\n'
    assert (
        normalise(svg)
        == '<svg>\n  <path d="M 0 0 " />\n  <path d="M 1 1\t"/>\n</svg>\n'
    )


def test_leaves_the_body_alone(normalise) -> None:
    """Only the tail and the line ends change, so the drawing survives."""
    svg = "<svg>\n  <rect/>\n  <rect/>\n</svg>\n\n\n"
    assert normalise(svg) == "<svg>\n  <rect/>\n  <rect/>\n</svg>\n"


def test_is_idempotent(normalise) -> None:
    """Normalising an already normalised drawing returns the same text."""
    once = normalise("<svg>  \n <rect/>  \n</svg>")
    assert normalise(once) == once
