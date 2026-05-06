"""Tests for the mechanical pre-analysis in brain_dump_processor.py."""

from __future__ import annotations

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from brain_dump_processor import (  # noqa: E402
    emotional_anchors,
    hesitation_rate,
    process,
    split_sentences,
    switching_markers_count,
    top_phrases,
    tokenize,
)


def test_split_sentences_handles_basic_punctuation():
    text = "I think this is fine. But maybe not? Actually, I don't know!"
    sents = split_sentences(text)
    assert len(sents) == 3
    assert sents[0].startswith("I think")
    assert sents[1].endswith("?")


def test_split_handles_empty():
    assert split_sentences("") == []
    assert split_sentences("   \n   ") == []


def test_hesitation_rate_picks_up_starters():
    sentences = [
        "Maybe I should try this.",
        "I'm not sure about it.",
        "I will definitely do it.",
        "Or maybe later.",
    ]
    rate = hesitation_rate(sentences)
    # 3 of 4 start with hesitation markers
    assert rate == 0.75


def test_switching_markers_counted():
    text = "I'll do A. But actually B is better. On the other hand C is cheaper."
    assert switching_markers_count(text) == 2


def test_emotional_anchors_finds_money_and_fear():
    text = "I want to make money but I'm worried I won't have enough income. The bills are scary."
    anchors = emotional_anchors(text)
    assert "money" in anchors
    assert "fear" in anchors
    assert anchors["money"] >= 2  # money + income + bills
    assert anchors["fear"] >= 2  # worried + scary


def test_emotional_anchors_omits_zero_categories():
    text = "I went to the store and bought eggs."
    anchors = emotional_anchors(text)
    # No emotional content — most categories should be absent
    assert len(anchors) <= 1


def test_top_phrases_finds_repeated_themes():
    text = (
        "I want to start a business. "
        "Starting a business is hard. "
        "But I want to start a business this year. "
        "Online business is what I want."
    )
    tokens = tokenize(text)
    phrases = top_phrases(tokens)
    # 'start' and 'business' together repeated → should appear
    flat = " ".join(phrases)
    assert "business" in flat


def test_full_process_returns_all_fields():
    text = (
        "ok so I've been thinking about this. "
        "Maybe I should start a SaaS. "
        "Or maybe an agency? "
        "I'm not sure. "
        "But actually content might be better. "
        "I want to make money but I'm worried."
    )
    result = process(text)
    assert "word_count" in result
    assert "sentence_count" in result
    assert "hesitation_rate" in result
    assert "switching_markers" in result
    assert "question_rate" in result
    assert "top_phrases" in result
    assert "emotional_anchors" in result
    assert result["word_count"] > 0
    assert result["sentence_count"] >= 5
    # Multiple "maybe" + "I'm not sure" + "But actually" → high hesitation/switching
    assert result["hesitation_rate"] > 0.2
    assert result["switching_markers"] >= 1
