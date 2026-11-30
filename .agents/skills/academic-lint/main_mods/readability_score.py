"""Scores for one measured part of a note, computed by textstat.

textstat is the only scorer.  The one thing it cannot do is exclude a word:
its difficult-word counter takes no vocabulary argument, so the course's own
terms are treated exactly like any other word.  That is a measured, accepted
difference from the previous engine and the reason this slice re-baselines.
"""

from dataclasses import dataclass
from functools import lru_cache

import textstat

from .readability_corpus import ensure_data
from .readability_extract import (
    _WORD_RE,
    MINIMUM_CARD_SENTENCES,
    MINIMUM_CARD_WORDS,
    MINIMUM_SENTENCES,
    MINIMUM_WORDS,
    SMOG_SENTENCES,
    card_text,
    course_vocabulary,
    english_share,
    prose_text,
    split_sentences,
)

"""Public symbols exported by this module."""
__all__ = ("ReadabilityScores", "card_scores", "measure", "score_text")

"""Score function per band name; the order is the band order."""
_SCORE_FUNCTIONS = {
    "flesch": textstat.flesch_reading_ease,
    "grade": textstat.flesch_kincaid_grade,
    "fog": textstat.gunning_fog,
    "smog": textstat.smog_index,
    "coleman_liau": textstat.coleman_liau_index,
    "ari": textstat.automated_readability_index,
    "dale_chall": textstat.dale_chall_readability_score,
}


def _word_sentences(prose: str) -> list[list[str]]:
    """Return the words of each sentence, dropping sentences with no words."""
    result: list[list[str]] = []
    for sentence in split_sentences(prose):
        words = [token.strip("'-") for token in _WORD_RE.findall(sentence)]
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
    """Score *prose* with textstat.

    *vocabulary* holds the course's own terms.  textstat's difficult-word
    count takes no word list, so those terms get no special treatment.
    """
    sentences = textstat.sentence_count(prose)
    return ReadabilityScores(
        words=textstat.lexicon_count(prose),
        sentences=sentences,
        letters=textstat.letter_count(prose),
        syllables=textstat.syllable_count(prose),
        flesch=_SCORE_FUNCTIONS["flesch"](prose),
        grade=_SCORE_FUNCTIONS["grade"](prose),
        fog=_SCORE_FUNCTIONS["fog"](prose),
        smog=(_SCORE_FUNCTIONS["smog"](prose) if sentences >= SMOG_SENTENCES else None),
        coleman_liau=_SCORE_FUNCTIONS["coleman_liau"](prose),
        ari=_SCORE_FUNCTIONS["ari"](prose),
        dale_chall=_SCORE_FUNCTIONS["dale_chall"](prose),
    )


@lru_cache(maxsize=None)
def _cached_scores(text: str, course_dir: str, cards: bool) -> ReadabilityScores | None:
    """Score one part of *text* once, however many rules ask about it."""
    ensure_data()
    textstat.set_lang("en_US")
    source = card_text(text) if cards else prose_text(text)
    sentences = _word_sentences(source)
    minimum_words = MINIMUM_CARD_WORDS if cards else MINIMUM_WORDS
    minimum_sentences = MINIMUM_CARD_SENTENCES if cards else MINIMUM_SENTENCES
    if sum(len(sentence) for sentence in sentences) < minimum_words:
        return None
    if len(sentences) < minimum_sentences:
        return None
    if english_share(source) < 0.6:
        return None
    return measure(source, course_vocabulary(course_dir))


def score_text(text: str, course_dir: str) -> ReadabilityScores | None:
    """Score one note's prose, or return ``None`` when it is too short."""
    return _cached_scores(text, course_dir, False)


def card_scores(text: str, course_dir: str) -> ReadabilityScores | None:
    """Score one note's cards, or return ``None`` when there are too few."""
    return _cached_scores(text, course_dir, True)
