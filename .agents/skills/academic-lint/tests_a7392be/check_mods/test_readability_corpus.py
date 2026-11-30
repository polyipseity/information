"""Tests for the vendored nltk archives and their loader."""

from pathlib import Path

import nltk
import pytest
import textstat
from main_mods.readability_corpus import CorpusMissing, bundled_root, ensure_data
from main_mods.readability_score import measure

"""Public symbols exported by this module (none)."""
__all__ = ()

"""Archive path to its expected byte size; upstream sizes are the contract."""
_ARCHIVES = {
    "corpora/cmudict.zip": 896_069,
    "corpora/words.zip": 757_777,
    "taggers/averaged_perceptron_tagger_eng.zip": 1_539_115,
}


def test_every_archive_is_present_and_no_tree_is_tracked():
    """Packed storage is the point, so no extracted tree may be tracked."""
    root = bundled_root()
    for relative, size in _ARCHIVES.items():
        archive = root / relative
        assert archive.is_file(), relative
        assert archive.stat().st_size == size, relative
    assert not (root / "corpora" / "cmudict").exists()


def test_loader_extracts_and_nltk_finds_every_package(monkeypatch: pytest.MonkeyPatch):
    """Extraction puts real trees where nltk looks, with download impossible."""

    def boom(*args: object, **kwargs: object) -> None:
        """Refuse any download attempt."""
        raise AssertionError("nltk.download must not be called")

    monkeypatch.setattr(nltk, "download", boom)
    root = ensure_data()
    assert root.is_dir()
    for probe in (
        "corpora/cmudict",
        "corpora/words",
        "taggers/averaged_perceptron_tagger_eng",
    ):
        assert nltk.data.find(probe)
    assert len(nltk.corpus.cmudict.dict()) > 100_000


def test_every_metric_scores_without_a_download(monkeypatch: pytest.MonkeyPatch):
    """A lint run must never reach the network, including on first use."""

    def boom(*args: object, **kwargs: object) -> None:
        """Refuse any download attempt."""
        raise AssertionError("nltk.download must not be called")

    monkeypatch.setattr(nltk, "download", boom)
    ensure_data()
    prose = (
        "The student reads a book about a simple circuit and a small lamp today. "
        "Intermodulation appears whenever two signals share one amplifier. "
    ) * 8
    for function in (
        textstat.flesch_reading_ease,
        textstat.flesch_kincaid_grade,
        textstat.gunning_fog,
        textstat.smog_index,
        textstat.coleman_liau_index,
        textstat.automated_readability_index,
        textstat.dale_chall_readability_score,
        textstat.syllable_count,
    ):
        assert function(prose) is not None
    assert measure(prose, frozenset()).words > 0


def test_loader_is_idempotent():
    """One extraction per process, not one per rule."""
    assert ensure_data() == ensure_data()


def test_missing_archive_raises(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """An incomplete vendor fails loudly instead of downloading."""
    monkeypatch.setattr("main_mods.readability_corpus._ROOT", tmp_path / "missing")
    monkeypatch.setattr("main_mods.readability_corpus._STATE", {})
    with pytest.raises(CorpusMissing):
        ensure_data()
