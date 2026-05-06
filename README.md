# Second Brain Auto-Builder

> A Claude / Agent skill that turns messy, scattered thoughts into a structured thinking system — including a **Thinking Profile** that mirrors back HOW you think, not just what you wrote.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-20%20passing-brightgreen)](tests/)
[![Skill format](https://img.shields.io/badge/format-Anthropic%20Skill-blue)](SKILL.md)

Created by **[Rafael Nikogosian](https://www.instagram.com/rafael.founder)** · Founder of **[Wronce.com](https://wronce.com/)** · **[@rafael.founder](https://www.instagram.com/rafael.founder)**

Built for **founders, creators, builders, and anyone who thinks for a living** — when your head is full of half-finished ideas, conflicting plans, and decisions you've been circling for weeks, this skill turns the noise into a sharper version of your own mind.

This is **not a summarizer.** It's a thinking mirror.

---

## What it does

```
   you  ───▶ paste a brain dump (50-5000 words)
                       │
                       ▼
       ╔══════════════════════════╗
       ║  Mechanical pre-analysis ║   ← word counts, hesitation rate,
       ║  (deterministic script)  ║     repeated phrases, emotional anchors
       ╚══════════════╤═══════════╝
                      │
                      ▼
       ╔══════════════════════════╗
       ║  Structured analysis     ║   ← topics, insights, patterns,
       ║  (model + skill prompt)  ║     contradictions, next steps,
       ╚══════════════╤═══════════╝     thinking profile
                      │
                      ▼
       ┌──────────────────────────┐
       │  📂 Topics               │
       │  🧠 Key Insights         │
       │  🔁 Patterns in Thinking │
       │  🧩 Connections          │
       │  ⚡ Next Steps           │
       │  🚫 What to Ignore       │
       │  🧠 Thinking Profile     │
       └──────────────────────────┘
```

Three things distinguish it from a generic "summarize my notes" tool:

1. **Pattern detection** — repeated themes, hidden priorities, contradictions, and emotional signals are surfaced explicitly with the implication for each ("you keep saying X → this means Y").
2. **Anti-generic guardrails** — explicit list of failure modes the skill must avoid: motivational-poster advice, tarot-card profile statements, surface-level emotion labels, mentor-cliché reframings.
3. **Thinking Profile** — three direct-address sentences ("You tend to...", "You prioritize...", "You struggle with...") tied to *specific evidence* in the input, not horoscope-style traits.

---

## Quick example

**Input** (founder spinning between business models):

> *"ok so I've been thinking about this for like 3 weeks now. I want to start something online. Maybe SaaS. SaaS would be cool because it's recurring and scalable but I don't have a technical co-founder...Maybe agency? Or content? I keep researching tools — bubble, webflow, framer, shopify — but haven't built anything. I keep telling my girlfriend I'll start next monday. It's been 6 mondays."*

**Generic AI output** (don't ship this):

> *"Here are some great ideas to consider! 1. Pick a path that aligns with your skills. 2. Start small and iterate. 3. Don't be afraid to fail!"*

**Second Brain Auto-Builder output:**

> 🔁 **Patterns in Thinking**
> - *[Repeated Theme]* You compare options 5 times in 200 words but never run a single test → Your loop is comparison, not validation
> - *[Hidden Priority]* Money is mentioned twice but 'proud' is mentioned once. Friends buying houses is mentioned once → The real motivator may be social, not financial
>
> 🧠 **Thinking Profile**
> - You tend to research three options before testing one — 'maybe' and 'or' appear 12 times in 200 words
> - You prioritize avoiding the wrong choice over making any choice. The risk you're optimizing against is regret, not failure
> - You struggle to commit until external pressure forces you. 'Maybe Monday' has happened six times — your default is delay until something outside you intervenes

That's the difference. Same input. One reads like a Pinterest board. The other reads like a friend who pays attention.

---

## Why this exists

Most "AI for clarity" tools either:

- summarize your notes (compresses words, doesn't surface meaning),
- give you generic productivity advice ("focus on what's important!"),
- or make a beautiful Notion template that you'll abandon in 2 weeks.

None of them tell you the *uncomfortable, specific* thing about how you think. This skill is built around the bet that the most valuable output of an AI thinking-partner is the moment it names a pattern you've been blind to.

---

## Output is structured JSON

Every output validates against a schema, so you can:

- pipe it into Notion / Obsidian / your own knowledge base,
- run it on a journaling habit (one entry per day → tracked thinking-profile drift over time),
- chain it into other agents (a "next-step coach" that reads your `next_steps` array).

```json
{
  "topics": [...],
  "key_insights": [...],
  "patterns": [
    {"type": "contradiction", "observation": "...", "implication": "..."}
  ],
  "connections": [...],
  "next_steps": [...],
  "ignore_list": [...],
  "thinking_profile": {
    "tendency": "You tend to...",
    "priority": "You prioritize...",
    "struggle": "You struggle with..."
  },
  "confidence": 0.84,
  "input_size_words": 197
}
```

Schemas in [`schemas/`](schemas/). The `output_renderer.py` script converts the JSON to the user-facing markdown shown above.

---

## Install

**Anthropic's Claude Code / Agent SDK / Cowork:**

```bash
git clone https://github.com/<your-org>/second-brain-auto-builder.git \
  ~/.claude/skills/second-brain-auto-builder
```

Then restart your client. The skill auto-triggers on prompts like *"help me make sense of these notes"*, *"I keep going in circles"*, *"what should I focus on?"*, or any time you paste a long stream of thoughts.

**Manual / programmatic use** (no Claude wrapper required):

```bash
cd second-brain-auto-builder
python scripts/brain_dump_processor.py --input my_dump.txt > stats.json
# Feed stats.json + raw dump into your model of choice
python scripts/validate_schema.py --input model_output.json
python scripts/output_renderer.py --input model_output.json
```

---

## Files

```
second-brain-auto-builder/
├── SKILL.md                     # the core — what the model reads
├── schemas/                     # JSON schema for output
├── scripts/
│   ├── brain_dump_processor.py  # mechanical pre-analysis
│   ├── output_renderer.py       # JSON → emoji-formatted markdown
│   └── validate_schema.py       # validates outputs against schema
├── examples/                    # 4 worked archetypes (full input + output)
├── tests/                       # 20 pytest cases — all green
├── LICENSE                      # MIT
└── README.md                    # this file
```

---

## Worked archetypes

Four full examples, each demonstrating a different failure mode the skill must avoid:

| File | Archetype | What it tests |
|---|---|---|
| `founder_indecision` | Aspiring founder switching between models | Decision paralysis, comparison-as-procrastination |
| `creative_burnout` | Creator with audience but bad economics | Reframing identity-problem as economics-problem |
| `career_transition` | Mid-career professional considering big change | Spousal context, research-as-avoidance |
| `relationship_clarity` | Person facing imminent engagement | Body-vs-language signals as data |

Read [`examples/`](examples/) for full inputs + outputs.

---

## Anti-generic guardrails

The skill ships with explicit guardrails for failure modes that turn "thinking AI" into productivity-Pinterest. The model is instructed to strip:

- Motivational-poster advice ("focus on what's important", "trust the process", "consistency is key")
- Mentor-clichés (no stoics, no journey-vs-destination)
- Tarot-card profile statements ("you have ambition" — anything that fits a stranger)
- Surface emotions ("you seem stressed" without specifying *what shape* the stress takes)
- Echoing the user back ("you said you're scattered" → "you seem scattered")
- Excessive hedging ("maybe", "perhaps") — calibrated confidence, or stay quiet

The full list lives in [`SKILL.md`](SKILL.md#anti-generic-guardrails).

---

## Run the tests

```bash
pip install pytest
pytest tests/ -v
```

All 20 tests pass. They cover schema validation, mechanical pre-analysis, and the JSON-to-markdown renderer.

---

## Roadmap

- [ ] Multi-language support (Russian, Spanish, Portuguese)
- [ ] Drift tracking — feed multiple entries over time, surface how the thinking profile evolves
- [ ] Notion / Obsidian export plugins
- [ ] Voice memo integration (`.m4a` → transcribed → analyzed in one step)
- [ ] "Stuck-pattern alarm" — flag when the same contradiction has appeared 3+ entries in a row

PRs welcome.

---

## Ethics

The Thinking Profile section can feel uncomfortably accurate. That's intentional — but it also means this skill should be used **on yourself, not on others**. Don't run someone else's journal through this without their consent. Don't use this as a manipulation tool for prospects, employees, or partners. The bar is: would the person whose thoughts these are want this analysis?

If the input contains explicit signals of crisis (severe self-harm ideation, acute psychiatric distress), the skill is the wrong tool. Direct the user to professional support, not to a structural analysis.

---

## License

MIT © **[Rafael Nikogosian](https://www.instagram.com/rafael.founder)** — build whatever you want with it.

---

<div align="center">

### Built by [Rafael Nikogosian](https://www.instagram.com/rafael.founder)

**Founder & Developer** · **[Wronce.com](https://wronce.com/)**

Web Studio & Digital Agency · Los Angeles, CA
AI Automation · SaaS Development · SEO · Web Development

<br />

[![Website](https://img.shields.io/badge/🌐_Website-Wronce.com-1f6feb?style=for-the-badge&labelColor=24292e)](https://wronce.com/)
[![Wronce.com](https://img.shields.io/badge/WRONCE.COM-000000?style=for-the-badge&logoColor=white)](https://wronce.com/)
[![Instagram](https://img.shields.io/badge/📷_Instagram-@rafael.founder-E4405F?style=for-the-badge&labelColor=24292e)](https://www.instagram.com/rafael.founder)
[![GitHub](https://img.shields.io/badge/💻_GitHub-rnarturovich-181717?style=for-the-badge&labelColor=24292e)](https://github.com/rnarturovich)

<br />

*If a Thinking Profile ever felt too accurate — drop a ⭐.
That's how the next builder finds this before they ship another "trust the process" reply.*

</div>
