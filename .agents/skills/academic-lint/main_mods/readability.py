"""Readability rules for course notes.

Seven textstat scores are computed for each topic note and compared against a single density limit. Only one direction is a defect: a value past its limit means the text is denser than a reader at this level can take. Prose written plainly is not a problem, so there is no floor. One formula past its limit is usually one long sentence or noun phrase; three or more mean the note is hard on every count, which is why the warning and the error are separate rules.

Prose, cards, and the alt text of the figures in each are measured apart, because they are read differently. A paragraph is read for sense, so its cards and its references are removed first. A card is read as a prompt and an answer, so only the card block is measured, and a note with too few cards to score says nothing. Alt text is what a screen reader speaks in place of a picture, so it is scored wherever it sits and reported against the figure rather than against the paragraph around it.

Maths, code, headings, image lines, and link targets carry no reading difficulty and are removed before counting. textstat computes the seven scores from what remains. Terms another note teaches are masked before six of the seven formulas count difficult words, Gunning Fog and Dale-Chall among them. A term no other note teaches scores like any other word. The scores describe the shape of the text, not whether a reader understands it: they are a target to write toward and never a number to game by padding or shredding a sentence.
"""

from collections.abc import Sequence
from dataclasses import dataclass

from .models import Severity, ValidationContext, ValidationMessage
from .readability_extract import (
    course_dir,
    split_sentences,
)
from .readability_score import (
    ReadabilityScores,
    alt_text_scores,
    card_alt_text_scores,
    card_scores,
    measure,
    score_text,
)
from .registry import RuleRegistry
from .utils import is_topic_note

"""Public symbols exported by this module."""
__all__ = (
    "BANDS",
    "RULE_REGISTRY",
    "Band",
    "ReadabilityScores",
    "alt_text_error",
    "alt_text_scores",
    "alt_text_warning",
    "card_alt_text_error",
    "card_alt_text_scores",
    "card_alt_text_warning",
    "card_readability_error",
    "card_readability_warning",
    "card_scores",
    "measure",
    "readability_error",
    "readability_warning",
    "score_text",
    "split_sentences",
    "violation_rule_id",
)

"""Registry of the readability rules; merged by the validator."""
RULE_REGISTRY = RuleRegistry()

"""One metric's density limit.

``below`` marks the metrics that run backwards.  Flesch reading ease rises as
the text gets easier, so a note is too dense when the number falls under its
limit rather than over it.
"""


@dataclass(frozen=True)
class Band:
    """A metric's limit, and which side of it counts as too dense."""

    limit: float
    below: bool = False


"""Density limit per metric.

A value past its limit is a violation.  There is no lower bound: plain, short
sentences are the target, and a formula that rewards padding has no place in
a linter that also asks for concision.
"""
BANDS: dict[str, Band] = {
    "flesch": Band(35.0, below=True),
    "grade": Band(13.0),
    "fog": Band(13.5),
    "smog": Band(13.0),
    "coleman_liau": Band(14.5),
    "ari": Band(13.5),
    "dale_chall": Band(8.8),
}

"""Human-readable name of each metric, in band order."""
_LABELS: dict[str, str] = {
    "flesch": "Flesch reading ease",
    "grade": "Flesch-Kincaid grade",
    "fog": "Gunning fog",
    "smog": "SMOG",
    "coleman_liau": "Coleman-Liau",
    "ari": "automated readability index",
    "dale_chall": "Dale-Chall",
}


@dataclass(frozen=True)
class _Violation:
    """One metric past its density limit."""

    name: str
    value: float
    limit: float
    below: bool


def _violations(scores: ReadabilityScores) -> list[_Violation]:
    """Return the metrics of *scores* that sit past their limit."""
    failed: list[_Violation] = []
    for name, band in BANDS.items():
        value = getattr(scores, name)
        if value is None:
            continue
        dense = value < band.limit if band.below else value > band.limit
        if dense:
            failed.append(_Violation(name, value, band.limit, band.below))
    return failed


def violation_rule_id(
    scores: ReadabilityScores, prefix: str = "readability"
) -> str | None:
    """Return the rule that should report *scores*, or ``None`` when clean.

    One or two metrics past their limit is weak evidence and stays a warning;
    three mean the text is hard on every count and is an error.  Several of
    the seven formulas are strongly correlated, so a single violation is
    usually one long sentence rather than a difficult note.
    """
    count = len(_violations(scores))
    if count == 0:
        return None
    return f"{prefix}_{'warning' if count <= 2 else 'error'}"


def _message(
    rule_id: str, failed: Sequence[_Violation], cards: bool
) -> ValidationMessage:
    """Build the message every readability rule shares."""
    detail = "; ".join(
        f"{_LABELS[violation.name]} {violation.value:.2f} "
        f"(wants {'at least' if violation.below else 'at most'} "
        f"{violation.limit:g})"
        for violation in failed
    )
    if rule_id.startswith("card_alt_text"):
        subject = f"the alt text inside the card block fails {len(failed)} of 7"
        advice = (
            "Rewrite the alt text as what the figure shows, in the words a "
            "learner hears in place of it: one short clause, no label that "
            "merely repeats the figure's name."
        )
    elif rule_id.startswith("alt_text"):
        subject = f"the alt text of the prose figures fails {len(failed)} of 7"
        advice = (
            "Rewrite the alt text as what the figure shows, in the words a "
            "learner hears in place of it: one short clause, no label that "
            "merely repeats the figure's name."
        )
    elif cards:
        subject = f"the card block fails {len(failed)} of 7 readability metrics"
        advice = (
            "Split a prompt that asks two things, and cut the answer to the "
            "term it has to give."
        )
    else:
        subject = f"{len(failed)} of 7 readability metrics are too dense"
        advice = (
            "Restructure rather than reword: merge or split sections, shorten "
            "the longest sentences, and cut clauses that carry no fact."
        )
    return ValidationMessage(
        rule_id,
        f"{subject}: {detail}. {advice}",
        Severity.WARNING if rule_id.endswith("warning") else Severity.ERROR,
    )


def _scores_for(
    ctx: ValidationContext, part: str = "prose"
) -> ReadabilityScores | None:
    """Return the scores for a topic note, or ``None`` for anything else."""
    if not is_topic_note(ctx):
        return None
    scorer = _SCORERS[part]
    return scorer(ctx.text, course_dir(ctx.path.parts), str(ctx.path))


"""The score function that measures each part of a note."""
_SCORERS = {
    "prose": score_text,
    "cards": card_scores,
    "alt text": alt_text_scores,
    "card alt text": card_alt_text_scores,
}


"""The rule-id prefix each part reports under."""
_PREFIXES: dict[str, str] = {
    "prose": "readability",
    "cards": "card_readability",
    "alt text": "alt_text_readability",
    "card alt text": "card_alt_text_readability",
}


def _report(ctx: ValidationContext, rule_id: str, part: str) -> list[ValidationMessage]:
    """Report *ctx* when *rule_id* is the level its scores reach."""
    scores = _scores_for(ctx, part)
    prefix = _PREFIXES[part]
    if scores is None or violation_rule_id(scores, prefix) != rule_id:
        return []
    return [_message(rule_id, _violations(scores), part == "cards")]


@RULE_REGISTRY.register()
def readability_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when one or two prose metrics sit past their limit."""
    return _report(ctx, "readability_warning", "prose")


@RULE_REGISTRY.register()
def readability_error(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when three or more prose metrics sit past their limit."""
    return _report(ctx, "readability_error", "prose")


@RULE_REGISTRY.register()
def card_readability_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when one or two card metrics sit past their limit."""
    return _report(ctx, "card_readability_warning", "cards")


@RULE_REGISTRY.register()
def card_readability_error(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when three or more card metrics sit past their limit."""
    return _report(ctx, "card_readability_error", "cards")


@RULE_REGISTRY.register()
def alt_text_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when one or two prose-figure alt-text metrics sit past their limit."""
    return _report(ctx, "alt_text_readability_warning", "alt text")


@RULE_REGISTRY.register()
def alt_text_error(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when three or more prose-figure alt-text metrics sit past their limit."""
    return _report(ctx, "alt_text_readability_error", "alt text")


@RULE_REGISTRY.register()
def card_alt_text_warning(ctx: ValidationContext) -> list[ValidationMessage]:
    """Warn when one or two in-card alt-text metrics sit past their limit."""
    return _report(ctx, "card_alt_text_readability_warning", "card alt text")


@RULE_REGISTRY.register()
def card_alt_text_error(ctx: ValidationContext) -> list[ValidationMessage]:
    """Error when three or more in-card alt-text metrics sit past their limit."""
    return _report(ctx, "card_alt_text_readability_error", "card alt text")
