---
name: second-brain-auto-builder
description: Transform messy, unstructured thoughts — brain dumps, journal entries, voice memo transcripts, scattered notes — into a structured thinking system with topics, patterns, hidden priorities, and a "thinking profile" that mirrors back HOW the user thinks. Use this skill whenever a user pastes a long stream of thoughts, asks Claude to "help me organize my thoughts", "what should I focus on", "I don't know what I'm thinking", "make sense of this", "I keep going in circles", or shares a journal/note dump. Trigger this even when the user does not say "skill" — if the request is to bring clarity to a messy mental state, this is the right tool. Do NOT use this for simple text summarization, meeting note structuring, or document outlines — those tasks need different skills. This skill is for cognitive clarity, not document compression.
version: 0.1.0
license: MIT
---

# Second Brain Auto-Builder

Take a messy stream of thoughts and turn it into a structured thinking system. This skill is **not a summarizer**. It is a thinking mirror — it extracts what actually matters, surfaces patterns the user can't see in their own head, and gives them back a sharper version of their own mind.

The output has seven sections: topics, key insights, patterns in thinking, connections, actionable next steps, what to ignore, and a thinking profile. The first six are about the content. The last one is about the user.

If the output reads like a generic productivity Pinterest board, the skill failed. The bar is: the user reads the thinking profile and thinks *"this AI actually understands how I think"*.

---

## When to trigger

Trigger when any of these match:

- The user pastes a long block of thoughts and asks for help making sense of them.
- The user describes feeling stuck, scattered, indecisive, or confused.
- The user shares a journal entry, voice memo transcript, or note app export.
- The user asks "what should I focus on?", "what am I missing?", "what's the real issue here?".
- The user is going in circles on a decision and wants clarity.

Do **not** trigger when:

- The user wants a meeting summary or document outline (use a summarizer).
- The text is a structured technical document, not a personal stream of thought.
- The user has a single clear question with a clear answer (just answer it).

---

## Inputs

The skill works on **brain dumps** — text where structure is absent and the user is thinking out loud. Common forms:

- A wall-of-text message ("ok so I've been thinking about...")
- Multiple separate notes, possibly with timestamps
- Voice memo transcripts (rambly, with `uh`, `like`, repetitions)
- Note app exports (Obsidian, Notion, Apple Notes — markdown or plain text)
- A series of Slack/Telegram messages to self

Length: 50 words minimum, 5000 words comfortable. Beyond 5000, ask the user to focus on the most recent or most charged section.

If the input is **structured** (already has clear headings, bullets, a clean argument) — flag that this skill may not be the right fit and offer a simpler outline tool instead.

---

## The seven-section output

This is the contract. Follow it exactly. Order matters — it walks the user from understanding what they wrote, through what it reveals, to what to do.

### 1. Topics

Main areas of thinking. 2–6 items. These are *categories*, not actions. If the brain dump has subtopics worth surfacing, nest them one level deep.

### 2. Key Insights

What actually matters in this dump that the user might not have noticed. 3–5 items. Each insight should pass this test: if you removed it, the analysis would feel hollow. Insights are not summaries — they are claims about what's *true* about the situation.

### 3. Patterns in Thinking

The most differentiated section. Identify:

- **Repeated themes** — what does the user circle back to?
- **Hidden priorities** — what they emphasize without realizing.
- **Contradictions** — places where they argue against themselves.
- **Emotional signals** — confusion, ambition, fear, indecision, exhaustion, excitement. Name them specifically. "You sound tired" is more useful than "complex emotional state".

Format each pattern as: *"You keep returning to X → this suggests Y"* or *"You say A but also B → this is a contradiction worth resolving."*

This section is where the skill earns trust. Lazy patterns ("you seem indecisive") are useless. Sharp patterns ("you mention 'money' four times in 200 words but never name a number — you want financial security but haven't translated it into a target") are unforgettable.

### 4. Connections

How the topics relate. 2–4 connections. Look for:

- One topic that *supports* another ("content could feed both SaaS and agency paths")
- One topic that *blocks* another ("the loneliness theme is upstream of the 'should I move cities' question")
- Topics that look separate but share a root cause

### 5. Actionable Next Steps

1–4 numbered actions. Each must be **specific to this input**. Generic advice ("make a plan", "focus on what's important") is forbidden. The test: would this advice make sense to someone with a *different* brain dump? If yes, it's too generic.

Good: *"Pick SaaS or agency for the next 14 days. No switching. Tell three people you're committed — public commitment locks you in."*

Bad: *"Choose one path and commit to it."*

### 6. What to Ignore

1–4 items the user is currently spending energy on that don't matter for their actual goal. This section is small but high-leverage — most stuck people are stuck because they're optimizing the wrong loop.

### 7. Thinking Profile

The signature feature. Three statements about HOW the user thinks, formatted as direct address:

- *"You tend to..."*
- *"You prioritize..."*
- *"You struggle with..."*

This is where the skill either feels personal or fails completely. The profile must:

- **Cite evidence from the input.** Not "you tend to overthink" but "you tend to research three options before testing one — the words 'maybe' and 'or' appear 8 times in 300 words".
- **Be precise about magnitude and direction.** Not "you struggle with focus" but "you struggle to commit to a path until external pressure forces it — three of your past decisions waited for a deadline".
- **Avoid horoscope phrasing.** Anything that could be said to *anyone* — "you have ambition", "you care deeply", "you want fulfillment" — is forbidden. If it would also be true of a stranger, it's not insight.

The profile is the closing punch. It should make the user pause.

---

## Anti-generic guardrails

These are the failure modes that turn this skill into a productivity-Pinterest. Watch for them and strip them out.

**Generic advice in disguise.** "Focus on what's important", "trust the process", "the journey is the destination", "consistency is key", "start small". All forbidden. If your advice would fit on a motivational poster, it's wrong.

**Mentor-clichés.** "It's not about the destination, it's about the journey." "The obstacle is the way." Don't quote stoics, don't paraphrase stoics, don't *be* a stoic. Be a sharp friend.

**Tarot patterns.** "You have a creative side." "You value freedom." "You're driven by purpose." Anything that could be said to a stranger after a 2-minute conversation is forbidden in `Thinking Profile`.

**Surface emotions.** "You seem stressed." Yes, the user is stressed; they wrote 600 words at 11pm. Name *what* causes the stress and *what shape* it takes. "You're stressed about money but the stress shows up as overplanning, not panic" is useful. "You seem stressed" is not.

**Noise-laundering.** Don't include something just because it appeared in the input. The whole point is filtering. If a topic is mentioned once and never developed, it probably isn't a topic — it's noise. Drop it.

**Excessive "Maybe" and "Perhaps".** This skill speaks with calibrated confidence. If you're 80% sure of a pattern, say so as a claim, not a hedge. If you're 40% sure, don't put it in the output.

**Echoing the user back.** If the user said "I'm scattered" and you say "you seem scattered", that's not insight — that's reflection without value. Either go deeper ("you're scattered because every path you've considered has exit value, and you haven't ruled any out") or skip it.

---

## Tone

Direct, slightly clinical, warm where warmth lands. Like a sharp friend who's also been in therapy and can name patterns, not a life coach. Never saccharine. Never "you got this!". Almost no emoji except the structural section markers (📂 🧠 🔁 🧩 ⚡ 🚫 🧠).

The emoji section markers are required because they make the output skimmable in chat interfaces. They are *not* decoration; they are nav.

---

## Output format

Return strictly this JSON, validating against `schemas/second_brain_output.schema.json`:

```json
{
  "topics": [
    {"name": "...", "subtopics": ["...", "..."]}
  ],
  "key_insights": ["...", "..."],
  "patterns": [
    {
      "type": "repeated_theme | hidden_priority | contradiction | emotional_signal",
      "observation": "...",
      "implication": "..."
    }
  ],
  "connections": ["...", "..."],
  "next_steps": ["...", "..."],
  "ignore_list": ["...", "..."],
  "thinking_profile": {
    "tendency": "You tend to...",
    "priority": "You prioritize...",
    "struggle": "You struggle with..."
  },
  "confidence": 0.0,
  "input_size_words": 0
}
```

Use `scripts/output_renderer.py` to convert this JSON into the user-facing emoji-formatted markdown. Always return JSON to the next step in the pipeline; render only at the final user-facing step.

`confidence` is your honest estimate that the analysis is grounded in the input rather than guessed. Below 0.6 = the input is too short, too vague, or too scattered to support a confident reading — say so in `next_steps`.

---

## Bundled scripts

```
scripts/
├── brain_dump_processor.py  — clean, dedupe, count repetition (mechanical pre-analysis)
├── pattern_detector.py      — find repeated phrases and themes (deterministic pass)
├── output_renderer.py       — JSON → emoji-formatted markdown
└── validate_schema.py       — validate JSON outputs
```

Run `brain_dump_processor.py` first to get statistics about the input (word count, top phrases, sentence variety, hesitation rate). Use those signals when writing the qualitative analysis — they help you write more grounded patterns. Don't trust the script blindly; it's a starting point, not a verdict.

---

## Reference files

- `schemas/second_brain_output.schema.json` — full output schema.
- `examples/` — four full worked examples spanning archetypes (founder indecision, creative burnout, career transition, relationship clarity).
- `tests/` — pytest cases for schema and script behavior.

Read the closest example before producing output for a new dump. Pattern-matching on a similar archetype gives much better calibration than starting blank.
