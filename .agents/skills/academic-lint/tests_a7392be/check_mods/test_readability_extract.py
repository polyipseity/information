"""Tests for extracting the parts of a note that readability rules measure."""

import pytest
from main_mods.readability_extract import (
    card_text,
    prose_text,
    split_parts,
    split_sentences,
)

"""Public symbols exported by this module (none)."""
__all__ = ()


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
