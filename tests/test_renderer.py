"""Tests that the JSON → markdown renderer produces the expected sections."""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXAMPLES_DIR = os.path.join(ROOT, "examples")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from output_renderer import render  # noqa: E402


def _load_example(name: str) -> dict:
    with open(os.path.join(EXAMPLES_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)["output"]


def test_render_includes_all_section_headers():
    data = _load_example("founder_indecision.json")
    output = render(data)
    for marker in ("📂", "🧠", "🔁", "🧩", "⚡", "🚫"):
        assert marker in output, f"Missing emoji marker {marker} in rendered output"


def test_render_thinking_profile_present():
    data = _load_example("founder_indecision.json")
    output = render(data)
    assert "You tend to" in output
    assert "You prioritize" in output
    assert "You struggle" in output


def test_render_low_confidence_gets_warning_footer():
    data = _load_example("founder_indecision.json").copy()
    data["confidence"] = 0.4
    output = render(data)
    assert "thin or scattered" in output
    assert "0.40" in output


def test_render_high_confidence_shows_clean_footer():
    data = _load_example("founder_indecision.json").copy()
    data["confidence"] = 0.9
    output = render(data)
    assert "0.90" in output
    assert "thin or scattered" not in output


def test_render_warnings_appear():
    data = _load_example("founder_indecision.json").copy()
    data["warnings"] = ["Input was unusually short", "Topic outside coverage"]
    output = render(data)
    assert "Input was unusually short" in output
    assert "Topic outside coverage" in output


def test_render_handles_pattern_types():
    data = _load_example("creative_burnout.json")
    output = render(data)
    # Pattern type labels should appear (humanized from enum values)
    assert "Hidden Priority" in output or "Repeated Theme" in output
