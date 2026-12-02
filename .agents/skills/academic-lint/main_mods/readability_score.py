"""Scores for one measured part of a note, computed by textstat.

Four metrics read the prose as written: Flesch reading ease and its grade, and
Coleman-Liau and the automated readability index.  Gunning Fog, SMOG, and
Dale-Chall rebuild textstat's formulas on a masked copy, where course terms and
proper nouns have been renamed.  Those three each define a difficult word, so a
familiar term stays out of their difficult-word count.  The counts come from
the original prose.
"""

from collections.abc import Callable
from dataclasses import dataclass
from functools import lru_cache

import textstat

from .readability_corpus import ensure_data
from .readability_extract import (
    MINIMUM_CARD_SENTENCES,
    MINIMUM_CARD_WORDS,
    MINIMUM_SENTENCES,
    MINIMUM_WORDS,
    SMOG_SENTENCES,
    WORD_RE,
    alt_text,
    card_alt_text,
    card_text,
    course_contributions,
    english_share,
    familiar_vocabulary,
    mask_familiar,
    prose_text,
    split_sentences,
)

"""Public symbols exported by this module."""
__all__ = (
    "ReadabilityScores",
    "alt_text_scores",
    "card_alt_text_scores",
    "card_scores",
    "measure",
    "score_text",
)

"""Score function per band name; the order is the band order."""
_SCORE_FUNCTIONS = {
    "flesch": textstat.flesch_reading_ease,
    "grade": textstat.flesch_kincaid_grade,
    "smog": textstat.smog_index,
    "coleman_liau": textstat.coleman_liau_index,
    "ari": textstat.automated_readability_index,
}

"""Dale-Chall adds this when the difficult ratio passes five per cent."""
_DALE_CHALL_ADJUSTMENT = 3.6365

"""The difficult ratio above which Dale-Chall adds its adjustment."""
_DALE_CHALL_THRESHOLD = 5.0

"""Gunning Fog weights words per sentence and difficult words equally."""
_FOG_FACTOR = 0.4

"""Dale-Chall's weight on its difficult-word ratio."""
_DALE_CHALL_RATIO_WEIGHT = 0.1579

"""Dale-Chall's weight on words per sentence."""
_DALE_CHALL_SENTENCE_WEIGHT = 0.0496

"""Syllables a word needs before Gunning Fog calls it difficult."""
_FOG_SYLLABLE_THRESHOLD = 3


def _fog(masked: str, words: int) -> float:
    """Compute Gunning Fog from masked text."""
    difficult = len(
        textstat.difficult_words_list(masked, _FOG_SYLLABLE_THRESHOLD, unique=False)
    )
    ratio = 100 * difficult / words if words else 0.0
    return _FOG_FACTOR * (textstat.words_per_sentence(masked) + ratio)


def _dale_chall(masked: str, words: int) -> float:
    """Compute Dale-Chall from masked text."""
    difficult = len(textstat.difficult_words_list(masked, 0, unique=False))
    ratio = 100 * difficult / words if words else 0.0
    score = (
        _DALE_CHALL_RATIO_WEIGHT * ratio
        + _DALE_CHALL_SENTENCE_WEIGHT * textstat.words_per_sentence(masked)
    )
    if ratio > _DALE_CHALL_THRESHOLD:
        score += _DALE_CHALL_ADJUSTMENT
    return score


def _word_sentences(prose: str) -> list[list[str]]:
    """Return the words of each sentence, dropping sentences with no words."""
    result: list[list[str]] = []
    for sentence in split_sentences(prose):
        words = [token.strip("'-") for token in WORD_RE.findall(sentence)]
        kept = [word for word in words if word]
        if kept:
            result.append(kept)
    return result


@dataclass(frozen=True)
class ReadabilityScores:
    """The counts and the seven scores computed from one note.

    ``smog`` is ``None`` when the note is too short for the formula to mean
    anything.  Every other score is always present, because
    :func:`score_text` refuses to score a note below the minimum length.
    """

    words: int
    sentences: int
    letters: int
    syllables: int
    flesch: float
    grade: float
    fog: float
    smog: float | None
    coleman_liau: float
    ari: float
    dale_chall: float


def measure(prose: str, vocabulary: frozenset[str]) -> ReadabilityScores:
    """Score *prose* with textstat, treating *vocabulary* as familiar.

    Three metrics read a copy with the course's terms and proper nouns renamed
    to an easy word: Gunning Fog and SMOG, which each count a word of three or
    more syllables as hard, and Dale-Chall, which counts a word outside its own
    list.  Those three define a difficult word, and a term this course teaches
    is not difficult to its reader.  The other four read the prose as written.
    Flesch reading ease and its grade weigh syllables, and Coleman-Liau and the
    automated readability index weigh letters; renaming a word would change
    their counts to describe a text nobody wrote.
    """
    masked = mask_familiar(prose, vocabulary)
    sentences = textstat.sentence_count(prose)
    words = textstat.lexicon_count(prose)
    return ReadabilityScores(
        words=words,
        sentences=sentences,
        letters=textstat.letter_count(prose),
        syllables=textstat.syllable_count(prose),
        flesch=_SCORE_FUNCTIONS["flesch"](prose),
        grade=_SCORE_FUNCTIONS["grade"](prose),
        fog=_fog(masked, words),
        smog=(
            _SCORE_FUNCTIONS["smog"](masked) if sentences >= SMOG_SENTENCES else None
        ),
        coleman_liau=_SCORE_FUNCTIONS["coleman_liau"](prose),
        ari=_SCORE_FUNCTIONS["ari"](prose),
        dale_chall=_dale_chall(masked, words),
    )


"""How each part of a note is extracted and how short it may be.

A note is scored once per part, so the four parts must not share a cache key.
Prose and cards have their own floors.  Alt text is a label a screen reader
speaks, not a paragraph, so it is measured against the prose floors: a short
alt string is skipped rather than reported for being one dense sentence.
"""
_PARTS: dict[str, tuple[Callable[[str], str], int, int]] = {
    "prose": (prose_text, MINIMUM_WORDS, MINIMUM_SENTENCES),
    "cards": (card_text, MINIMUM_CARD_WORDS, MINIMUM_CARD_SENTENCES),
    "alt text": (alt_text, MINIMUM_WORDS, MINIMUM_SENTENCES),
    "card alt text": (card_alt_text, MINIMUM_WORDS, MINIMUM_SENTENCES),
}


@lru_cache(maxsize=None)
def _cached_scores(
    text: str, course_dir: str, note_path: str, part: str
) -> ReadabilityScores | None:
    """Score one part of *text* once, however many rules ask about it."""
    ensure_data()
    textstat.set_lang("en_US")
    source_fn, minimum_words, minimum_sentences = _PARTS[part]
    source = source_fn(text)
    sentences = _word_sentences(source)
    if sum(len(sentence) for sentence in sentences) < minimum_words:
        return None
    if len(sentences) < minimum_sentences:
        return None
    if english_share(source) < 0.6:
        return None
    vocabulary = familiar_vocabulary(course_contributions(course_dir), note_path)
    return measure(source, vocabulary)


def score_text(text: str, course_dir: str, note_path: str) -> ReadabilityScores | None:
    """Score one note's prose, or return ``None`` when it is too short."""
    return _cached_scores(text, course_dir, note_path, "prose")


def card_scores(text: str, course_dir: str, note_path: str) -> ReadabilityScores | None:
    """Score one note's cards, or return ``None`` when there are too few."""
    return _cached_scores(text, course_dir, note_path, "cards")


def alt_text_scores(
    text: str, course_dir: str, note_path: str
) -> ReadabilityScores | None:
    """Score the alt text of the note's prose figures, or ``None`` if too short."""
    return _cached_scores(text, course_dir, note_path, "alt text")


def card_alt_text_scores(
    text: str, course_dir: str, note_path: str
) -> ReadabilityScores | None:
    """Score the alt text of figures inside cards, or ``None`` if too short."""
    return _cached_scores(text, course_dir, note_path, "card alt text")
