# Examples

Four full worked examples spanning very different brain-dump archetypes. Each
example file contains the original `input` (the messy thoughts) and the
target `output` (a fully-structured analysis matching the schema).

Use them as:

- **Few-shot prompts** when calling the model. Pass one or two whose archetype
  is closest to the user's situation.
- **Test fixtures** for the schema validator and the test suite.
- **Calibration reference** when you're not sure how sharp a `Thinking Profile`
  should look. Compare your draft against the closest archetype and ask whether
  yours is as specific.

| File | Archetype | What it tests |
|---|---|---|
| `founder_indecision.json` | Aspiring founder spinning between business models | Decision paralysis, comparison-as-procrastination, social pressure |
| `creative_burnout.json` | Creator with audience but failing economics | Identity vs. economics framing, audience-segmentation issues |
| `career_transition.json` | Mid-career professional considering big change | Risk asymmetry within a marriage, research-as-avoidance |
| `relationship_clarity.json` | Person facing imminent engagement, uncertain | Body-vs-language signals, external-validation patterns |

## What makes these examples worth keeping

Each one demonstrates a specific failure mode the skill must avoid:

- `founder_indecision` shows what a *non-generic* `next_steps` section looks
  like — every action references something specific from the input.
- `creative_burnout` shows reframing a presented problem ("creative crisis") as
  the structural problem underneath ("audience-pricing mismatch"). This is
  often the highest-leverage move the skill makes.
- `career_transition` shows handling a multi-stakeholder decision (the wife is
  not in the room but is the strongest force in the dump).
- `relationship_clarity` shows respecting body-language and pre-verbal signals
  as data, not noise.

If you're extending this skill with new examples, the bar is: the `Thinking
Profile` should make the user pause. If it could fit any stranger, rewrite it.
