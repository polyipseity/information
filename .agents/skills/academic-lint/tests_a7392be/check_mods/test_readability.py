"""Tests for the readability rules.

The fixtures check textstat's own counts: 119 words, 639 letters, and 5 sentences for Coleman-Liau, and a six-monosyllable sentence for Flesch reading ease. The syllable cases check that the score delegates to textstat rather than counting by hand.
"""

from dataclasses import replace

import pytest
import textstat
from anyio import Path
from main_mods.models import Frontmatter, Severity, ValidationContext
from main_mods.readability import (
    BANDS,
    RULE_REGISTRY,
    ReadabilityScores,
    alt_text_error,
    alt_text_scores,
    alt_text_warning,
    card_alt_text_error,
    card_alt_text_scores,
    card_alt_text_warning,
    card_readability_error,
    card_readability_warning,
    card_scores,
    measure,
    readability_error,
    readability_warning,
    score_text,
    violation_rule_id,
)
from main_mods.readability_corpus import ensure_data
from main_mods.readability_extract import (
    ABBREVIATIONS,
    english_share,
    prose_text,
    split_sentences,
)

"""Public symbols exported by this module (none)."""
__all__ = ()

ensure_data()

"""A note path inside a real course, so the topic-note predicate holds."""
NOTE_PATH = Path("/tmp/special/academia/HKUST/ELEC 2400/note.md")

"""Text that is hard on every metric: long words, no short connectives."""
HEAVY = " ".join(
    [
        "Electromagnetic characterization demonstrates considerable "
        "intermodulation variability."
    ]
    * 24
)

"""Nine short sentences, one too few for SMOG to be meaningful."""
LIGHT = " ".join(
    ["The student reads a book about a simple circuit and a small lamp today."] * 9
)

"""Scores that sit inside every band, used as the level test's baseline."""
BASELINE = ReadabilityScores(
    words=200,
    sentences=12,
    letters=900,
    syllables=300,
    flesch=50.0,
    grade=12.5,
    fog=12.5,
    smog=12.0,
    coleman_liau=12.5,
    ari=12.5,
    dale_chall=8.0,
)

"""Dense text with one taught term and one name, used to pin the mask."""
VOCABULARY_NOTE = (
    "The electromagnetic characterization demonstrates considerable "
    "intermodulation variability. "
) * 6 + ("The student reads a book about a simple circuit and a small lamp today. ") * 8

"""Text with one name that Fog's own definition treats as familiar."""
NAME_NOTE = ("The field was quantified by Faraday in that laboratory session. ") * 10


def make_ctx(text: str, name: str = "note.md") -> ValidationContext:
    """Build a topic-note context without touching the filesystem."""
    return ValidationContext(
        path=Path(f"/tmp/special/academia/HKUST/ELEC 2400/{name}"),
        text=text,
        front="",
        data=Frontmatter(
            tags=["flashcard/active/special/academia/HKUST/ELEC_2400"],
        ),
        body=text,
        session_headers=[],
        ast=None,
    )


def test_maths_is_not_counted_as_words():
    """A formula contributes no words to the sentence it sits in."""
    scores = measure(prose_text("Energy is $E = mc^2$ stored."), frozenset())
    assert scores.words == 3


@pytest.mark.parametrize(
    ("word", "syllables"),
    [
        ("cat", 1),
        ("table", 2),
        ("running", 2),
        ("business", 2),
        ("science", 2),
        ("beautiful", 3),
        ("queue", 1),
        ("the", 1),
        ("apple", 2),
        ("people", 2),
        ("self-contained", 3),
    ],
)
def test_syllables_are_pinned(word: str, syllables: int):
    """Syllable counts are CMUdict facts, so a drift means the data changed."""
    assert measure(word, frozenset()).syllables == syllables
    assert measure(word, frozenset()).syllables == textstat.syllable_count(word)


def test_coleman_liau_reference_text():
    """44 six-letter plus 75 five-letter words give 639 letters in 119 words and 5 sentences. Coleman-Liau is 0.058 * (639 / 119 * 100) - 0.296 * (5 / 119 * 100) - 15.8 = 14.10."""
    words = ["a" * 6] * 44 + ["a" * 5] * 75
    sentences = []
    index = 0
    for size in (24, 24, 24, 24, 23):
        sentences.append(" ".join(words[index : index + size]) + ".")
        index += size
    scores = measure(prose_text(" ".join(sentences)), frozenset())
    assert scores.words == 119
    assert scores.sentences == 5
    assert scores.letters == 639
    assert scores.coleman_liau == pytest.approx(14.10, abs=0.01)


def test_flesch_reference_sentence():
    """Six one-syllable words in one sentence score 116.15."""
    scores = measure(prose_text("The cat sat on the mat."), frozenset())
    assert scores.words == 6
    assert scores.sentences == 1
    assert scores.syllables == 6
    assert scores.flesch == pytest.approx(116.15, abs=0.01)


def test_course_terms_lower_fog_and_dale_chall():
    """A term the course teaches is not a hard word for its reader."""
    unmasked = measure(VOCABULARY_NOTE, frozenset())
    masked = measure(VOCABULARY_NOTE, frozenset({"intermodulation"}))
    assert unmasked.fog == pytest.approx(13.75, abs=0.01)
    assert masked.fog == pytest.approx(12.19, abs=0.01)
    assert masked.dale_chall == pytest.approx(9.72, abs=0.01)
    assert masked.fog < unmasked.fog
    assert masked.words == unmasked.words == 154
    assert masked.sentences == unmasked.sentences == 14


def test_the_mask_leaves_the_counts_alone():
    """Only difficulty moves, so every count comes from the unmasked prose."""
    scores = measure(NAME_NOTE, frozenset())
    assert (scores.words, scores.sentences) == (100, 10)
    assert scores.letters == textstat.letter_count(NAME_NOTE)


def test_a_proper_noun_lowers_both_formulas():
    """A person's name is familiar jargon, not a difficult word."""
    scores = measure(NAME_NOTE, frozenset())
    assert scores.fog == pytest.approx(12.0, abs=0.01)
    assert scores.dale_chall == pytest.approx(8.87, abs=0.01)


def test_short_note_is_skipped():
    """Below 120 words a score is noise, so nothing is reported."""
    text = " ".join(["This sentence has ten simple words in it total."] * 5)
    assert (
        score_text(text, "/tmp/no-such-course", "/tmp/no-such-course/note.md") is None
    )


def test_non_english_note_is_skipped():
    """A note in another script is not measured in English units."""
    text = "老子是道家學派的創始人。他主張無為而治。"
    assert english_share(text) == 0.0
    assert (
        score_text(text, "/tmp/no-such-course", "/tmp/no-such-course/note.md") is None
    )


def test_smog_is_skipped_below_ten_sentences():
    """SMOG needs about ten sentences; the other six metrics still score."""
    assert LIGHT.count(".") == 9
    scores = score_text(LIGHT, "/tmp/no-such-course", "/tmp/no-such-course/note.md")
    assert scores is not None
    assert scores.sentences == 9
    assert scores.smog is None
    assert scores.flesch is not None


def test_only_dense_text_violates():
    """Plain and simple prose is the target, so nothing fires below the limit."""
    assert violation_rule_id(replace(BASELINE, flesch=95.0)) is None
    assert violation_rule_id(replace(BASELINE, grade=4.0)) is None
    assert violation_rule_id(replace(BASELINE, dale_chall=2.0)) is None


def test_level_follows_the_violation_count():
    """One or two violations warn; three make it an error; none say nothing."""
    assert violation_rule_id(BASELINE) is None
    assert violation_rule_id(replace(BASELINE, flesch=20.0)) == "readability_warning"
    two = replace(BASELINE, flesch=20.0, grade=20.0)
    assert violation_rule_id(two) == "readability_warning"
    three = replace(BASELINE, flesch=20.0, grade=20.0, fog=20.0)
    assert violation_rule_id(three) == "readability_error"


def test_rules_report_a_heavy_note_as_an_error():
    """A note outside every band produces one error and no warning."""
    ctx = make_ctx(HEAVY)
    errors = readability_error(ctx)
    assert len(errors) == 1
    assert errors[0].severity is Severity.ERROR
    assert errors[0].rule_id == "readability_error"
    assert "of 7 readability metrics are too dense" in errors[0].msg
    assert readability_warning(ctx) == []


def test_rules_ignore_a_container_page():
    """An index page is not a topic note, so it is never scored."""
    ctx = make_ctx(HEAVY, name="index.md")
    assert readability_warning(ctx) == []
    assert readability_error(ctx) == []


def test_card_rules_score_the_card_block_alone():
    """Dense cards in a clean note are reported by the card rules only."""
    cards = "".join(
        "- electromagnetic characterization demonstration ::@:: "
        "considerable intermodulation variability appears in the "
        "characterization\n"
        for _ in range(6)
    )
    ctx = make_ctx(
        "## section\nA short and plain sentence of prose.\n\n---\n\n"
        "Flashcards for this section are as follows:\n" + cards
    )
    assert readability_warning(ctx) == []
    assert readability_error(ctx) == []
    assert len(card_readability_error(ctx)) == 1
    assert card_readability_warning(ctx) == []


def test_card_rules_skip_a_note_with_few_cards():
    """Four cards are needed before a card block is worth scoring."""
    text = (
        "## section\nProse.\nFlashcards for this section are as follows:\n"
        "- electromagnetic characterization ::@:: intermodulation variability\n"
    )
    ctx = make_ctx(text)
    assert (
        card_scores(text, "/tmp/no-such-course", "/tmp/no-such-course/note.md") is None
    )
    assert card_readability_warning(ctx) == []
    assert card_readability_error(ctx) == []


def test_rules_are_registered_under_their_own_names():
    """The validator merges this registry, so ids must match function names."""
    ids = {rid for rid, _ in RULE_REGISTRY.items()}
    assert ids == {
        "readability_warning",
        "readability_error",
        "card_readability_warning",
        "card_readability_error",
        "alt_text_warning",
        "alt_text_error",
        "card_alt_text_warning",
        "card_alt_text_error",
    }
    assert set(BANDS) == {
        "flesch",
        "grade",
        "fog",
        "smog",
        "coleman_liau",
        "ari",
        "dale_chall",
    }


def test_scoring_ignores_the_scored_notes_own_headings(tmp_path):
    """A note cannot certify its own body by naming the term in a heading."""
    own_text = "## intermodulation\n" + VOCABULARY_NOTE
    (tmp_path / "note.md").write_text(own_text, encoding="utf-8")
    own = score_text(
        own_text,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert own is not None
    assert own.fog == pytest.approx(13.75, abs=0.01)


def test_a_term_another_note_teaches_counts_as_familiar(tmp_path):
    """A term a different note introduces is one the reader has met."""
    (tmp_path / "other.md").write_text("## intermodulation\n", encoding="utf-8")
    shared = score_text(
        "## unrelated\n" + VOCABULARY_NOTE,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert shared is not None
    assert shared.fog == pytest.approx(12.19, abs=0.01)


def test_smog_reads_the_masked_copy(tmp_path):
    """A polysyllable the course teaches must not raise SMOG.

    SMOG weighs every word of three syllables or more, so a taught term such
    as ``intermodulation`` would otherwise count against a note that is
    entitled to use it.  The mask renames it, so SMOG falls with Fog.
    """
    (tmp_path / "other.md").write_text("## intermodulation\n", encoding="utf-8")
    shared = score_text(
        "## unrelated\n" + VOCABULARY_NOTE,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert shared is not None
    assert shared.smog is not None
    raw = textstat.smog_index(VOCABULARY_NOTE)
    assert shared.smog < raw


def test_smog_still_counts_an_untaught_polysyllable(tmp_path):
    """A hard word no note teaches is still hard to SMOG."""
    (tmp_path / "other.md").write_text("## intermodulation\n", encoding="utf-8")
    untaught = score_text(
        "## unrelated\n" + HEAVY,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert untaught is not None
    assert untaught.smog is not None
    assert untaught.smog > 13.0


def test_masking_never_raises_a_letter_or_syllable_metric(tmp_path):
    """The mask must not inflate the metrics that weigh letters or syllables.

    It renames a taught term to ``thing``, which is longer than most function
    words, so applying it to a letter-based metric would raise that metric and
    report a text nobody wrote.  Only the three difficult-word metrics read it.
    """
    (tmp_path / "other.md").write_text("## intermodulation\n", encoding="utf-8")
    masked_scores = score_text(
        "## unrelated\n" + VOCABULARY_NOTE,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert masked_scores is not None
    raw = measure(VOCABULARY_NOTE, frozenset())
    assert masked_scores.letters == raw.letters
    assert masked_scores.syllables == raw.syllables
    assert masked_scores.words == raw.words
    assert masked_scores.sentences == raw.sentences
    assert masked_scores.flesch == raw.flesch
    assert masked_scores.grade == raw.grade
    assert masked_scores.coleman_liau == raw.coleman_liau
    assert masked_scores.ari == raw.ari
    assert masked_scores.fog < raw.fog
    assert masked_scores.smog < raw.smog


def test_flesch_reads_the_unmasked_copy(tmp_path):
    """Flesch weighs syllables, not vocabulary, so the mask leaves it alone."""
    (tmp_path / "other.md").write_text("## intermodulation\n", encoding="utf-8")
    shared = score_text(
        "## unrelated\n" + VOCABULARY_NOTE,
        str(tmp_path),
        str(tmp_path / "note.md"),
    )
    assert shared is not None
    assert shared.flesch == pytest.approx(
        textstat.flesch_reading_ease(VOCABULARY_NOTE), abs=0.01
    )


"""A figure whose alt text is dense enough to score on its own."""
HEAVY_ALT = (
    "Electromagnetic characterization demonstrates considerable "
    "intermodulation variability. "
) * 20


def test_alt_text_is_measured_apart_from_the_prose():
    """A dense figure description fails the alt rule, not the prose rule."""
    prose = (
        "## section\nThe student reads a book about a simple circuit and a "
        "small lamp today. " * 10
    )
    text = prose + f"\n![{HEAVY_ALT}](figure.png)\n"
    ctx = make_ctx(text)
    assert readability_warning(ctx) == []
    assert readability_error(ctx) == []
    assert len(alt_text_error(ctx)) == 1
    assert alt_text_warning(ctx) == []


def test_alt_text_inside_a_card_is_charged_to_the_card_alt_rule():
    """Alt text in a card is the card's problem, not the prose's."""
    cards = "".join(
        "- what does the diagram show ::@:: a plain answer. "
        f"<p> ![{HEAVY_ALT}](figure.png)\n"
        for _ in range(4)
    )
    text = (
        "## section\nA short and plain sentence of prose.\n\n---\n\n"
        "Flashcards for this section are as follows:\n" + cards
    )
    ctx = make_ctx(text)
    assert len(card_alt_text_error(ctx)) == 1
    assert alt_text_warning(ctx) == []
    assert alt_text_error(ctx) == []


def test_a_note_with_no_image_has_no_alt_score():
    """No image means nothing to score, so the alt rules stay silent."""
    text = "## section\n" + HEAVY
    assert alt_text_scores(text, "/tmp/no-such-course", "/tmp/x/note.md") is None
    assert card_alt_text_scores(text, "/tmp/no-such-course", "/tmp/x/note.md") is None
    ctx = make_ctx(text)
    assert alt_text_warning(ctx) == []
    assert alt_text_error(ctx) == []
    assert card_alt_text_warning(ctx) == []
    assert card_alt_text_error(ctx) == []


def test_every_abbreviation_survives_a_sentence_split():
    """The splitter protects each listed abbreviation, so its count is a contract."""
    assert len(ABBREVIATIONS) == 26
    for abbreviation in ABBREVIATIONS:
        prose = f"The value is measured, {abbreviation} it holds."
        assert len(split_sentences(prose)) == 1, abbreviation
