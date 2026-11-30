"""Tests for extracting the parts of a note that readability rules measure.

The familiarity tests pin which terms come from other notes, and check that
masking leaves every word boundary and full stop in place.
"""

import pytest
from main_mods.readability_corpus import ensure_data
from main_mods.readability_extract import (
    card_text,
    familiar_vocabulary,
    mask_familiar,
    note_contribution,
    prose_text,
    split_parts,
    split_sentences,
)

"""Public symbols exported by this module (none)."""
__all__ = ()

ensure_data()


def test_prose_text_removes_markup():
    """Maths, code, headings, images, and hrefs must not reach the counters."""
    text = (
        "---\ntags: []\n---\n"
        "## the energy\n"
        "See [the capacitor](capacitor.md) for $E = 1/2 C V^2$ and `C`.\n"
        "![a drawing](figure.svg)\n"
        "{@{ energy }@}\n"
    )
    prose = prose_text(text)
    assert "the energy" not in prose
    assert "tags" not in prose
    assert "1/2" not in prose
    assert "figure.svg" not in prose
    assert "capacitor" in prose
    assert "energy" in prose


def test_card_text_splits_a_card_into_two_sentences():
    """A two-sided card holds two sentences, not one run-on."""
    sentences = split_sentences(card_text("question ::@:: answer"))
    assert [sentence.strip() for sentence in sentences] == ["question", "answer"]


def test_prose_and_cards_are_separate():
    """A card block leaves the prose, and the prose leaves the cards."""
    text = (
        "## section\n"
        "Plain prose about a resistor.\n"
        "\n"
        "---\n"
        "\n"
        "Flashcards for this section are as follows:\n"
        "- what a resistor does ::@:: it limits current\n"
    )
    prose, cards = split_parts(text)
    assert "Plain prose" in prose
    assert "resistor does" not in prose
    assert "limits current" in cards
    assert "Plain prose" not in cards


def test_card_block_ends_at_the_next_heading():
    """A heading closes the card block, so later prose is measured as prose."""
    text = (
        "Flashcards for this section are as follows:\n"
        "- one ::@:: two\n"
        "## next\n"
        "Prose after the cards.\n"
    )
    prose, cards = split_parts(text)
    assert "Prose after the cards" in prose
    assert "Prose after the cards" not in cards


def test_references_section_is_not_prose():
    """Provenance is a citation list, so it is measured as neither part."""
    text = (
        "## body\n"
        "A sentence of prose.\n"
        "## references\n"
        "- McDermott, K. B. & Roediger, H. L. III (2023). Memory.\n"
    )
    prose, cards = split_parts(text)
    assert "A sentence of prose" in prose
    assert "McDermott" not in prose + cards


def test_table_rows_are_not_prose():
    """A table is read cell by cell, so it never becomes one long sentence."""
    text = (
        "## section\n"
        "Prose before the table.\n\n"
        "| Term | Meaning |\n"
        "| --- | --- |\n"
        "| alpha | the first thing, described at length for the reader |\n\n"
        "Prose after the table.\n"
    )
    prose = prose_text(text)
    assert "Prose before" in prose
    assert "Prose after" in prose
    assert "alpha" not in prose
    assert "Term" not in prose


def test_thematic_break_is_not_a_sentence():
    """A rule line is layout, and counting it would deflate the sentence mean."""
    prose, _ = split_parts("One sentence.\n\n---\n\nAnother sentence.\n")
    assert "---" not in prose


@pytest.mark.parametrize(
    ("prose", "expected"),
    [
        ("Seen in Fig. 4 and Eq. 2 of Ref. 7.", 1),
        ("Vol. 3, pp. 12-19, viz. the annex.", 1),
        ("Two sentences here. And another.", 2),
        ("Refs. 3 and 4 are cited.", 1),
        ("I use the app. It is small.", 2),
        ("I play the piano. Much is clear.", 2),
    ],
)
def test_splitter_protects_extended_abbreviations(prose: str, expected: int):
    """An abbreviation keeps its dot; an ordinary word does not."""
    assert len(split_sentences(prose)) == expected


def test_a_note_contributes_its_headings_and_aliases():
    """Familiarity comes from what the course names, not from body prose."""
    text = (
        "---\naliases:\n  - Kirchhoff voltage law\n---\n"
        "## Admittance\nAdmittance is not this note's contribution.\n"
    )
    contribution = note_contribution(text)
    assert {"admittance", "kirchhoff", "voltage", "law"} <= contribution
    assert "contribution" not in contribution


def test_the_scored_note_is_left_out_of_its_own_vocabulary():
    """A note's own headings cannot certify its own body as familiar."""
    contributions = {
        "/course/a.md": frozenset({"alpha"}),
        "/course/b.md": frozenset({"beta"}),
    }
    assert familiar_vocabulary(contributions, "/course/a.md") == frozenset({"beta"})


def test_a_single_note_course_has_no_familiar_terms():
    """With no other note, there is nothing the reader is assumed to know."""
    contributions = {"/course/a.md": frozenset({"alpha"})}
    assert familiar_vocabulary(contributions, "/course/a.md") == frozenset()


def test_masking_keeps_words_and_sentences_intact():
    """Only the token changes, so counts other than difficulty cannot move."""
    prose = "Intermodulation appears. The student reads a book."
    masked = mask_familiar(prose, frozenset({"intermodulation"}))
    assert masked == "thing appears. The student reads a book."
    assert masked.count(".") == prose.count(".")


def test_a_sentence_initial_capital_is_not_taken_for_a_name():
    """A capitalized first word is grammar, not a proper noun."""
    prose = "Electromagnetic characterization matters here."
    assert mask_familiar(prose, frozenset()) == prose


def test_a_name_shaped_proper_noun_is_masked():
    """A capitalized non-initial word inside a sentence is a name."""
    prose = "The field was quantified by Faraday in that session."
    assert mask_familiar(prose, frozenset()) == (
        "The field was quantified by thing in that session."
    )


def test_a_name_after_an_abbreviation_is_masked():
    """An abbreviation's full stop is not a sentence boundary."""
    prose = "The result, e.g. Faraday in that session, is well known."
    assert mask_familiar(prose, frozenset()) == (
        "The result, e.g. thing in that session, is well known."
    )


def test_a_possessive_name_is_masked():
    """An apostrophe stays inside the name, so it cannot block the mask."""
    prose = "The field followed Faraday's notes in that session."
    assert mask_familiar(prose, frozenset()) == (
        "The field followed thing notes in that session."
    )


def test_masking_is_case_insensitive_for_course_terms():
    """A heading word is familiar whatever case the body uses."""
    prose = "Admittance and admittance differ here."
    assert mask_familiar(prose, frozenset({"admittance"})) == (
        "thing and thing differ here."
    )
