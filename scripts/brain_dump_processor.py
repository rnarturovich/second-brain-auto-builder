#!/usr/bin/env python3
"""
brain_dump_processor.py
=======================

Mechanical pre-analysis of a brain dump. The model handles the qualitative
work (insights, patterns, thinking profile). This script handles the
deterministic measurements that ground that qualitative work.

USAGE
-----

    python brain_dump_processor.py --input dump.txt --out stats.json
    cat dump.txt | python brain_dump_processor.py --stdin
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from typing import List

WORD_RE = re.compile(r"\b[A-Za-z']+\b")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")

HESITATION_STARTS = (
    "maybe", "i think", "i'm not sure", "or", "or maybe",
    "perhaps", "i guess", "kind of", "sort of", "i don't know",
)
SWITCHING_MARKERS = (
    "but actually", "or maybe", "on the other hand", "then again",
    "but also", "wait", "actually no", "scratch that",
)

EMOTIONAL_ANCHORS = {
    "money": ("money", "income", "revenue", "salary", "afford", "broke", "rich", "wealth", "cash", "bills"),
    "fear": ("scared", "scary", "afraid", "worried", "anxious", "panic", "terrified", "fear", "dread", "nervous"),
    "time": ("time", "deadline", "late", "slow", "fast", "soon", "tomorrow", "yesterday", "month", "year"),
    "growth": ("grow", "scale", "expand", "improve", "better", "level up", "progress", "evolve", "develop"),
    "relationship": ("friend", "family", "partner", "wife", "husband", "girlfriend", "boyfriend", "team", "alone", "lonely"),
    "freedom": ("free", "freedom", "stuck", "trapped", "leave", "quit", "escape", "independent"),
    "exhaustion": ("tired", "exhausted", "burned", "burnout", "drained", "overwhelmed", "done"),
    "ambition": ("want", "dream", "vision", "goal", "build", "create", "launch", "ship"),
}

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "is", "are", "was", "were",
    "be", "been", "being", "have", "has", "had", "do", "does", "did", "to",
    "of", "in", "on", "at", "for", "with", "by", "from", "as", "that", "this",
    "it", "its", "i", "you", "we", "they", "he", "she", "him", "her", "them",
    "my", "your", "our", "their", "me", "us", "so", "not", "no", "yes",
    "will", "would", "can", "could", "should", "just", "about", "what",
    "when", "where", "how", "why", "who", "im", "m", "s", "t", "re", "ve", "ll",
}


def split_sentences(text: str) -> List[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    parts = SENTENCE_END.split(cleaned)
    return [p.strip() for p in parts if p.strip()]


def tokenize(text: str) -> List[str]:
    return WORD_RE.findall(text.lower())


def hesitation_rate(sentences: List[str]) -> float:
    if not sentences:
        return 0.0
    hits = 0
    for s in sentences:
        s_lower = s.lower().lstrip()
        if any(s_lower.startswith(h) for h in HESITATION_STARTS):
            hits += 1
    return round(hits / len(sentences), 4)


def switching_markers_count(text: str) -> int:
    text_lower = text.lower()
    return sum(text_lower.count(m) for m in SWITCHING_MARKERS)


def emotional_anchors(text: str) -> dict:
    text_lower = " " + text.lower() + " "
    out = {}
    for anchor, words in EMOTIONAL_ANCHORS.items():
        count = 0
        for w in words:
            count += len(re.findall(rf"\b{re.escape(w)}", text_lower))
        if count > 0:
            out[anchor] = count
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


def top_phrases(tokens: List[str], top_k: int = 12) -> List[str]:
    """Surface repeated 2- and 3-grams that aren't pure stopwords."""
    bigrams = []
    trigrams = []
    for i in range(len(tokens) - 1):
        bg = " ".join(tokens[i:i + 2])
        if not all(t in STOPWORDS for t in bg.split()):
            bigrams.append(bg)
    for i in range(len(tokens) - 2):
        tg = " ".join(tokens[i:i + 3])
        if not all(t in STOPWORDS for t in tg.split()):
            trigrams.append(tg)

    bi_counts = [(p, c) for p, c in Counter(bigrams).most_common(top_k * 2) if c >= 2]
    tri_counts = [(p, c) for p, c in Counter(trigrams).most_common(top_k) if c >= 2]

    seen = set()
    out = []
    for phrase, _ in tri_counts + bi_counts:
        if any(phrase in s and phrase != s for s in seen):
            continue
        seen.add(phrase)
        out.append(phrase)
        if len(out) >= top_k:
            break
    return out


def question_rate(sentences: List[str]) -> float:
    if not sentences:
        return 0.0
    return round(sum(1 for s in sentences if s.endswith("?")) / len(sentences), 4)


def process(text: str) -> dict:
    sentences = split_sentences(text)
    tokens = tokenize(text)
    return {
        "word_count": len(tokens),
        "sentence_count": len(sentences),
        "avg_sentence_length": round(len(tokens) / len(sentences), 2) if sentences else 0,
        "hesitation_rate": hesitation_rate(sentences),
        "switching_markers": switching_markers_count(text),
        "question_rate": question_rate(sentences),
        "top_phrases": top_phrases(tokens),
        "emotional_anchors": emotional_anchors(text),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--input", help="Path to brain dump text file.")
    src.add_argument("--stdin", action="store_true", help="Read from stdin.")
    parser.add_argument("--out", help="Write JSON output to this file (default: stdout).")
    args = parser.parse_args()

    text = sys.stdin.read() if args.stdin else open(args.input, "r", encoding="utf-8").read()
    if not text.strip():
        print("Empty input.", file=sys.stderr)
        return 2

    result = process(text)
    payload = json.dumps(result, indent=2, ensure_ascii=False)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(payload)
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
