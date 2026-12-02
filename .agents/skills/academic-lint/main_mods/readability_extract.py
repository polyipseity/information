"""Extract the text the readability rules measure.

A note has prose and a card block. The prose score reads one and the card score reads the other. This module removes frontmatter, headings, references, maths, code, markup, and tables before scoring. It also counts how much of the text is English and collects the terms each note contributes, so a score can mask words the course has already introduced.
"""

import re
from collections.abc import Mapping, Sequence
from functools import lru_cache
from pathlib import Path, PurePosixPath

import nltk

from .utils import FRONT_RE

"""Public symbols exported by this module."""
__all__ = (
    "ABBREVIATIONS",
    "alt_text",
    "card_alt_text",
    "card_text",
    "course_contributions",
    "course_dir",
    "english_share",
    "familiar_vocabulary",
    "mask_familiar",
    "note_contribution",
    "prose_text",
    "split_parts",
    "split_sentences",
    "WORD_RE",
)

"""Placeholder used while protecting abbreviations and decimal points."""
_DOT = "\ue000"

"""Abbreviations whose full stop does not end a sentence."""
_ABBREVIATIONS = (
    "e.g.",
    "i.e.",
    "etc.",
    "approx.",
    "vs.",
    "cf.",
    "fig.",
    "al.",
    "no.",
    "i.a.",
    "viz.",
    "resp.",
    "ibid.",
    "pp.",
    "vol.",
    "ch.",
    "sec.",
    "tab.",
    "eqn.",
    "eqs.",
    "refs.",
    "eq.",
    "ref.",
    "figs.",
    "secs.",
    "tabs.",
)

"""Public alias of the abbreviations the sentence splitter protects."""
ABBREVIATIONS = _ABBREVIATIONS

"""Shortest note the rules speak about, in words."""
MINIMUM_WORDS = 120
"""Shortest note the rules speak about, in sentences."""
MINIMUM_SENTENCES = 8

"""Shortest card block the card rules speak about, in words."""
MINIMUM_CARD_WORDS = 60
"""Shortest card block the card rules speak about, in sentences."""
MINIMUM_CARD_SENTENCES = 4

"""Sentence SMOG needs before its estimate is meaningful."""
SMOG_SENTENCES = 10

"""Word pattern; a token always starts with a letter."""
_WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\-]*")

"""Public alias of the token pattern, for modules that split the same text."""
WORD_RE = _WORD_RE

"""The separator line that opens a section's card block."""
_CARD_SEPARATOR_RE = re.compile(
    r"^\s*flashcards? for (?:this |the )?section\b", re.IGNORECASE
)

"""A heading, which closes a card block and a reference list."""
_HEADING_RE = re.compile(r"^#{1,6}\s")

"""Section names that hold provenance rather than prose."""
_REFERENCE_HEADINGS = frozenset({"references", "reference", "bibliography", "sources"})

"""A thematic break, which is layout rather than prose."""
_THEMATIC_BREAK_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")

"""Card markup, which marks a line as a card wherever it appears."""
_CARD_LINE_RE = re.compile(r"::@::|:@:")


def split_parts(text: str) -> tuple[str, str]:
    """Return the note's prose and its card text, separated.

    A card block opens on the separator line the linter asks for, or on any
    line carrying card markup, and runs to the next heading.  The references
    section is provenance, not prose, so it is dropped from both.  Thematic
    breaks, headings, and frontmatter go with them: none of it is read.
    """
    front = FRONT_RE.match(text)
    body = text[front.end() :] if front else text
    prose_lines: list[str] = []
    card_lines: list[str] = []
    in_cards = False
    skip_below = 0
    for line in body.splitlines():
        if _HEADING_RE.match(line):
            in_cards = False
            level = len(line) - len(line.lstrip("#"))
            if skip_below:
                if level <= skip_below:
                    skip_below = 0
                continue
            title = line.lstrip("#").strip().strip(":").lower()
            if title in _REFERENCE_HEADINGS:
                skip_below = level
            continue
        if skip_below:
            continue
        if _THEMATIC_BREAK_RE.match(line):
            continue
        if _CARD_SEPARATOR_RE.match(line):
            in_cards = True
            continue
        if in_cards or _CARD_LINE_RE.search(line):
            card_lines.append(line)
        else:
            prose_lines.append(line)
    return "\n".join(prose_lines), "\n".join(card_lines)


def _clean(text: str) -> str:
    """Strip the markup that carries no reading difficulty.

    A table is a lookup structure read cell by cell, not prose read as a
    sentence, so its rows leave with the code and the maths.  Left in, a
    four-row glossary counts as one enormous sentence and drags every metric
    with it.
    """
    body = text
    body = re.sub(r"```.*?```", " ", body, flags=re.DOTALL)
    body = re.sub(r"~~~.*?~~~", " ", body, flags=re.DOTALL)
    body = re.sub(r"`[^`]*`", " ", body)
    body = re.sub(r"\$\$.*?\$\$", " ", body, flags=re.DOTALL)
    body = re.sub(r"\$[^$]*\$", " ", body)
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.DOTALL)
    body = re.sub(r"<[^>]+>", " ", body)
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", body)
    body = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
    body = re.sub(r"\{@\{(.*?)\}@\}", r"\1", body, flags=re.DOTALL)
    body = body.replace("::@::", ". ").replace(":@:", ". ")
    body = re.sub(r"^\s*\|.*$", "", body, flags=re.MULTILINE)
    body = re.sub(r"^\s*[-:]+\s*$", "", body, flags=re.MULTILINE)
    body = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", body, flags=re.MULTILINE)
    return body.replace("|", " ")


"""An image, whose brackets hold the alt text a screen reader reads."""
_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")


def _alt_text(text: str) -> str:
    """Return the alt text of every image in *text*, as one readable block.

    Alt text is a phrase a screen reader speaks in place of a picture, so it
    is prose the learner hears and no picture replaces it.  Its markup is
    still markup, though: maths and code inside an alt string carry no
    reading difficulty either.
    """
    parts: list[str] = []
    for match in _IMAGE_RE.finditer(text):
        cleaned = _clean(match.group(1))
        if cleaned.strip():
            parts.append(cleaned)
    return " ".join(parts)


def prose_text(text: str) -> str:
    """Return the prose a learner reads, without cards, references, or markup."""
    return _clean(split_parts(text)[0])


def card_text(text: str) -> str:
    """Return the card text a learner is quizzed with, without markup."""
    return _clean(split_parts(text)[1])


def alt_text(text: str) -> str:
    """Return the alt text of figures in the note's prose.

    Alt text is measured apart from the prose it sits in, so a figure whose
    description is unreadable is reported against the figure rather than
    against the paragraph around it.
    """
    return _alt_text(split_parts(text)[0])


def card_alt_text(text: str) -> str:
    """Return the alt text of figures shown inside a card."""
    return _alt_text(split_parts(text)[1])


def split_sentences(prose: str) -> list[str]:
    """Split *prose* into sentences, protecting abbreviations in any case."""
    pattern = (
        r"\b(?:"
        + "|".join(re.escape(abbreviation) for abbreviation in _ABBREVIATIONS)
        + r")"
    )
    protected = re.sub(
        pattern,
        lambda match: match.group().replace(".", _DOT),
        prose,
        flags=re.IGNORECASE,
    )
    protected = re.sub(r"(?<=\d)\.(?=\d)", _DOT, protected)
    parts = re.split(r"[.!?]+(?:\s+|$)", protected)
    return [part.replace(_DOT, ".") for part in parts if part.strip()]


def english_share(text: str) -> float:
    """Return the share of letters in *text* that are ASCII letters.

    A note below 60% is written mostly in another script, most often
    classical Chinese, and the English formulas say nothing useful about it.
    """
    letters = [char for char in text if char.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for char in letters if char.isascii()) / len(letters)


"""A word the formula may treat as familiar, standing in for the real token."""
_FAMILIAR_PLACEHOLDER = "thing"


def note_contribution(text: str) -> frozenset[str]:
    """Return the terms one note contributes to its course's vocabulary.

    A heading names a concept the course teaches, and an alias names the same
    concept another way, so both count as familiar.  Body prose does not: a
    word merely used in a sentence is not thereby introduced.
    """
    words: set[str] = set()
    for match in re.finditer(r"^#{1,6}\s+(.+)$", text, flags=re.MULTILINE):
        words.update(_terms(match.group(1)))
    front = FRONT_RE.match(text)
    if front:
        words.update(_alias_terms(front.group(1)))
    return frozenset(words)


@lru_cache(maxsize=None)
def course_contributions(course_dir: str) -> dict[str, frozenset[str]]:
    """Map each note path in *course_dir* to the terms it contributes.

    One scan serves the whole course, so scoring N notes stays one pass over
    the directory rather than N passes.
    """
    root = Path(course_dir)
    if not root.is_dir():
        return {}
    contributions: dict[str, frozenset[str]] = {}
    for note in sorted(root.rglob("*.md")):
        try:
            text = note.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        contributions[str(note.resolve())] = note_contribution(text)
    return contributions


def familiar_vocabulary(
    contributions: Mapping[str, frozenset[str]], note_path: str
) -> frozenset[str]:
    """Return the terms every note but *note_path* contributes.

    A note's own headings describe what it is about, so crediting them would
    let the note certify its own body as familiar.  A term another note
    introduces is one the reader has already met.
    """
    resolved = str(Path(note_path).resolve())
    others = [terms for path, terms in contributions.items() if path != resolved]
    if not others:
        return frozenset()
    return frozenset().union(*others)


def mask_familiar(prose: str, vocabulary: frozenset[str]) -> str:
    """Rename each familiar token in *prose* to a short easy word.

    textstat defines a difficult word by contrast with what the reader knows,
    which is a course term or a proper noun, so those tokens are renamed
    before the formula sees them.  The shared splitter names sentence starts,
    so the full stop in an abbreviation does not disqualify a name after it.
    An apostrophe belongs to the name, so a possessive is masked as well.
    Renaming in place keeps every full stop and word boundary, so no count
    other than difficulty moves.
    """
    matches = list(_WORD_RE.finditer(prose))
    if not matches:
        return prose
    starts: set[int] = set()
    cursor = 0
    for sentence in split_sentences(prose):
        at = prose.find(sentence, cursor)
        if at < 0:
            continue
        first = _WORD_RE.search(sentence)
        if first is not None:
            starts.add(at + first.start())
        cursor = at + len(sentence)
    tags = nltk.pos_tag([match.group() for match in matches], lang="eng")
    spans: list[tuple[int, int]] = []
    for index, match in enumerate(matches):
        token = match.group()
        named = (
            match.start() not in starts
            and tags[index][1] == "NNP"
            and token[:1].isupper()
            and token[1:].replace("'", "").isalpha()
        )
        if token.lower() in vocabulary or named:
            spans.append((match.start(), match.end()))
    masked = prose
    for start, end in reversed(spans):
        masked = masked[:start] + _FAMILIAR_PLACEHOLDER + masked[end:]
    return masked


def _terms(line: str) -> set[str]:
    """Return the lowercased words of *line* that are at least two letters."""
    return {
        word.lower() for word in _WORD_RE.findall(line) if len(word.strip("'-")) >= 2
    }


def _alias_terms(front: str) -> set[str]:
    """Return the words of the frontmatter's ``aliases`` entries."""
    words: set[str] = set()
    inside = False
    for line in front.splitlines():
        if re.match(r"^aliases\s*:", line):
            inside = True
            words.update(_terms(line.split(":", 1)[1]))
        elif inside and re.match(r"^\s*-\s+", line):
            words.update(_terms(line))
        elif line and not line[0].isspace() and not line.startswith("-"):
            inside = False
    return words


def course_dir(parts: Sequence[str]) -> str:
    """Return the course directory of a note, which is ``academia/<I>/<C>``."""
    lowered = [part.lower() for part in parts]
    for index, part in enumerate(lowered):
        if part == "academia":
            return str(PurePosixPath(*parts[: index + 3]))
    return str(PurePosixPath(*parts[:-1]))
