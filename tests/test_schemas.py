"""Tests that examples + edge cases validate against the output schema."""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCHEMAS_DIR = os.path.join(ROOT, "schemas")
EXAMPLES_DIR = os.path.join(ROOT, "examples")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from validate_schema import load_schema, validate  # noqa: E402


def _load(p: str) -> dict:
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def test_schema_loads():
    schema = load_schema()
    assert schema["title"] == "SecondBrainOutput"


def test_all_example_outputs_validate():
    """Every bundled example's `output` field must match the schema."""
    schema = load_schema()
    for fname in (
        "founder_indecision.json",
        "creative_burnout.json",
        "career_transition.json",
        "relationship_clarity.json",
    ):
        example = _load(os.path.join(EXAMPLES_DIR, fname))
        errors = validate(example["output"], schema)
        assert not errors, f"{fname} failed schema validation: {errors}"


def test_invalid_output_caught_missing_required():
    schema = load_schema()
    bad = {
        "topics": [{"name": "X"}],
        # missing key_insights, patterns, connections, etc.
    }
    errors = validate(bad, schema)
    assert errors, "Expected errors for output missing required fields"
    assert any("key_insights" in e for e in errors)
    assert any("patterns" in e for e in errors)


def test_invalid_thinking_profile_pattern_caught():
    """The thinking_profile fields must start with specific phrases."""
    schema = load_schema()
    bad = {
        "topics": [{"name": "X"}, {"name": "Y"}],
        "key_insights": ["a" * 20, "b" * 20, "c" * 20],
        "patterns": [
            {"type": "repeated_theme", "observation": "a" * 20, "implication": "b" * 20},
            {"type": "contradiction", "observation": "c" * 20, "implication": "d" * 20},
        ],
        "connections": ["a" * 20, "b" * 20],
        "next_steps": ["x" * 25],
        "ignore_list": ["x" * 15],
        "thinking_profile": {
            "tendency": "I am a wise person who teaches lessons today",  # doesn't start with "You tend to..."
            "priority": "You prioritize growth over comfort always now",
            "struggle": "You struggle with commitment under all pressure",
        },
        "confidence": 0.7,
        "input_size_words": 200,
    }
    errors = validate(bad, schema)
    assert any("tendency" in e for e in errors), errors


def test_topic_must_have_name():
    schema = load_schema()
    bad = {
        "topics": [{"subtopics": ["a", "b"]}],  # missing name
        "key_insights": ["a" * 20, "b" * 20, "c" * 20],
        "patterns": [
            {"type": "repeated_theme", "observation": "a" * 20, "implication": "b" * 20},
            {"type": "contradiction", "observation": "c" * 20, "implication": "d" * 20},
        ],
        "connections": ["a" * 20, "b" * 20],
        "next_steps": ["x" * 25],
        "ignore_list": ["x" * 15],
        "thinking_profile": {
            "tendency": "You tend to do something reasonable and clear",
            "priority": "You prioritize the right thing in this case",
            "struggle": "You struggle with letting go of small decisions",
        },
        "confidence": 0.7,
        "input_size_words": 200,
    }
    errors = validate(bad, schema)
    assert any("name" in e for e in errors)


def test_confidence_clamped():
    schema = load_schema()
    bad = {
        "topics": [{"name": "X"}, {"name": "Y"}],
        "key_insights": ["a" * 20, "b" * 20, "c" * 20],
        "patterns": [
            {"type": "repeated_theme", "observation": "a" * 20, "implication": "b" * 20},
            {"type": "contradiction", "observation": "c" * 20, "implication": "d" * 20},
        ],
        "connections": ["a" * 20, "b" * 20],
        "next_steps": ["x" * 25],
        "ignore_list": ["x" * 15],
        "thinking_profile": {
            "tendency": "You tend to do something reasonable and clear",
            "priority": "You prioritize the right thing in this case",
            "struggle": "You struggle with letting go of small decisions",
        },
        "confidence": 1.5,  # out of range
        "input_size_words": 200,
    }
    errors = validate(bad, schema)
    assert any("confidence" in e for e in errors)
