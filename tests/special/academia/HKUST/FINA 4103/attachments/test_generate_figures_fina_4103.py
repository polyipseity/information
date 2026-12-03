"""Test the trailing-newline guarantee in the FINA 4103 figure generator."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

"""Public API of this test module (empty)."""
__all__ = ()

"""Path to the FINA 4103 figure generator, six parents up from this test file."""
GENERATOR = (
    Path(__file__).parents[6]
    / "special/academia/HKUST/FINA 4103/attachments/generate_figures.py"
)


def _load() -> ModuleType:
    """Import the generator by path; it is a script, not an importable package."""
    spec = importlib.util.spec_from_file_location("fina4103_figures", GENERATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {GENERATOR}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_generator_is_where_the_tree_expects_it() -> None:
    """Guard the path arithmetic in ``_load``, which is easy to get wrong."""
    assert GENERATOR.is_file(), f"expected the generator at {GENERATOR}"
    assert _load().__file__ == str(GENERATOR)


def test_normalise_adds_the_missing_newline() -> None:
    """A drawing with no trailing newline gets exactly one."""
    normalise = _load()._normalise_text_output

    assert normalise("<svg/>") == "<svg/>\n"


def test_normalise_leaves_one_newline_alone() -> None:
    """A drawing that is already correct is returned unchanged."""
    normalise = _load()._normalise_text_output

    assert normalise("<svg/>\n") == "<svg/>\n"


def test_normalise_collapses_several_newlines() -> None:
    """A blank tail of any length comes down to one newline."""
    normalise = _load()._normalise_text_output

    assert normalise("<svg/>\n\n") == "<svg/>\n"
    assert normalise("<svg/>\n\n\n\n") == "<svg/>\n"
    assert normalise("<svg/>\r\n\r\n") == "<svg/>\n"


def test_normalise_drops_whitespace_after_the_last_newline() -> None:
    """Whitespace sitting on the lines after the last newline goes with them."""
    normalise = _load()._normalise_text_output

    assert normalise("<svg/>\n  \n\t\n") == "<svg/>\n"


def test_normalise_leaves_the_body_alone() -> None:
    """Only the tail is rewritten, so newlines inside the drawing survive."""
    normalise = _load()._normalise_text_output

    svg = "<svg>\n  <rect/>\n  <rect/>\n</svg>\n\n\n"
    assert normalise(svg) == "<svg>\n  <rect/>\n  <rect/>\n</svg>\n"


def test_normalise_strips_trailing_whitespace_from_every_line() -> None:
    """A line that ends in spaces or a tab is stripped, and the file still gets one newline."""
    normalise = _load()._normalise_text_output

    svg = '<svg>\n  <path d="M 0 0 " />   \n  <path d="M 1 1\t"/>\t\n</svg>\n'
    assert (
        normalise(svg)
        == '<svg>\n  <path d="M 0 0 " />\n  <path d="M 1 1\t"/>\n</svg>\n'
    )
