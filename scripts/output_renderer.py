#!/usr/bin/env python3
"""
output_renderer.py
==================

Convert a SecondBrainOutput JSON object into the user-facing emoji-formatted
markdown that the SKILL.md output_format describes.

The skill always returns JSON internally so downstream tools (Notion exports,
agent pipelines, automations) can consume the structured form. This renderer
is the final step before showing it to a human.

USAGE
-----

    python output_renderer.py --input output.json
    cat output.json | python output_renderer.py --stdin
"""

from __future__ import annotations

import argparse
import json
import sys


def render(data: dict) -> str:
    lines: list[str] = []

    # Topics
    lines.append("📂 **Topics**")
    for t in data.get("topics", []):
        lines.append(f"- {t['name']}")
        for st in t.get("subtopics", []) or []:
            lines.append(f"  - {st}")
    lines.append("")

    # Key Insights
    lines.append("🧠 **Key Insights**")
    for insight in data.get("key_insights", []):
        lines.append(f"- {insight}")
    lines.append("")

    # Patterns
    lines.append("🔁 **Patterns in Thinking**")
    for p in data.get("patterns", []):
        type_label = p["type"].replace("_", " ").title()
        lines.append(f"- *[{type_label}]* {p['observation']} → {p['implication']}")
    lines.append("")

    # Connections
    lines.append("🧩 **Connections**")
    for c in data.get("connections", []):
        lines.append(f"- {c}")
    lines.append("")

    # Next Steps
    lines.append("⚡ **Actionable Next Steps**")
    for i, step in enumerate(data.get("next_steps", []), start=1):
        lines.append(f"{i}. {step}")
    lines.append("")

    # Ignore List
    lines.append("🚫 **What to Ignore**")
    for item in data.get("ignore_list", []):
        lines.append(f"- {item}")
    lines.append("")

    # Thinking Profile
    lines.append("🧠 **Thinking Profile**")
    profile = data.get("thinking_profile", {})
    for key in ("tendency", "priority", "struggle"):
        if key in profile:
            lines.append(f"- {profile[key]}")
    lines.append("")

    # Footer with confidence (only if low — surface concerns)
    confidence = data.get("confidence")
    if confidence is not None and confidence < 0.6:
        lines.append(f"_Analysis confidence: {confidence:.2f} — input was thin or scattered. Treat as a starting point, not a verdict._")
    elif confidence is not None:
        lines.append(f"_Analysis confidence: {confidence:.2f}_")

    warnings = data.get("warnings") or []
    if warnings:
        lines.append("")
        lines.append("**⚠️ Notes:**")
        for w in warnings:
            lines.append(f"- {w}")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--input", help="Path to JSON file.")
    src.add_argument("--stdin", action="store_true", help="Read JSON from stdin.")
    args = parser.parse_args()

    raw = sys.stdin.read() if args.stdin else open(args.input, "r", encoding="utf-8").read()
    data = json.loads(raw)
    print(render(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
