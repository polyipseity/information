"""Snapshot fixture case lists shared by the two snapshot test modules.

The split is derived from one set, so the modules always partition the
fixtures exactly once.
"""

from pathlib import Path

from tests.scripts.convert_wiki.conftest import markdownlint_payload

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Absolute path to the snapshot fixture directory."""
SNAPSHOT_DIRECTORY = Path(__file__).resolve(strict=True).parent / "snapshots"

"""Fixtures excluded from the fast module."""
SLOW_SNAPSHOT_CASES: frozenset[str] = frozenset(
    {
        "Fourier transform",
        "Hamiltonian mechanics",
        "Hilbert's Nullstellensatz",
        "Lagrangian mechanics",
        "RLC circuit",
        "Routhian mechanics",
        "Schrödinger equation",
        "Zeeman effect",
        "hydrogen atom",
        "independent set (graph theory)",
        "max-flow min-cut theorem",
        "moment of inertia",
        "particle in a box",
        "path-integral formulation",
        "quantum harmonic oscillator",
        "special relativity",
        "wave–particle duality",
    }
)


def all_snapshot_cases() -> list[str]:
    """Return every snapshot fixture name, sorted."""
    return sorted(
        path.name.removesuffix(".input.html")
        for path in SNAPSHOT_DIRECTORY.glob("*.input.html")
    )


def slow_snapshot_cases() -> list[str]:
    """Return the fixtures in the slow set."""
    return [case for case in all_snapshot_cases() if case in SLOW_SNAPSHOT_CASES]


def fast_snapshot_cases() -> list[str]:
    """Return the fixtures outside the slow set."""
    return [case for case in all_snapshot_cases() if case not in SLOW_SNAPSHOT_CASES]


class TestSnapshotCasePartition:
    """Every fixture is asserted exactly once across the two test modules."""

    def test_slow_names_have_fixtures(self) -> None:
        """No slow name is a typo."""
        assert SLOW_SNAPSHOT_CASES <= set(all_snapshot_cases())

    def test_fast_and_slow_cover_every_fixture(self) -> None:
        """The union is every fixture, with no overlap."""
        slow = set(slow_snapshot_cases())
        fast = set(fast_snapshot_cases())
        assert slow & fast == set()
        assert slow | fast == set(all_snapshot_cases())


def test_markdownlint_payload_is_the_converted_text() -> None:
    """The linter must see what the converter emitted, reflowed or not."""
    text = "|a|b|\n|---|---|\n|longcell|2|"
    assert markdownlint_payload(text) == text
