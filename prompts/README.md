# Prompts

Ready-to-use prompts for each stage of the product development process. These aren't meant to replace your thinking. They structure how you collaborate with an AI agent so you get more useful output at each stage.

---

## How each prompt is structured

Every prompt file follows the same format:

1. **When to use this**: the right moment to reach for it
2. **What to feed it**: what context or inputs the agent needs
3. **The prompt**: the exact text to paste into your session
4. **What to do with the output**: how to evaluate and act on the result
5. **Common failure modes**: what tends to go wrong and how to fix it

Two prompts use a conversational loop format instead of producing one-shot output:
- `problem-shaping/clarify-ambiguity.md`
- `prototyping/course-correct.md`

These follow the same structure but instruct the agent to guide a back-and-forth conversation rather than returning a single response.

---

## Prompts vs. skills

- **Prompts** work in any AI tool. Paste one when you want a specific task done in a specific way, and edit it to fit.
- **Skills** (in [`skills/`](../skills/)) are installed once in Claude, ChatGPT or Codex, and the AI uses them automatically when your request matches.

Some prompts overlap with a skill:
- `problem-shaping/clarify-ambiguity.md` and the [`problem-shaping`](../skills/problem-shaping/SKILL.md) skill
- `prototyping/first-pass-build.md` and the [`prototyping`](../skills/prototyping/SKILL.md) skill
- `evaluation/review-output.md` and the [`evaluation`](../skills/evaluation/SKILL.md) skill
- `evaluation/ship-or-kill.md` and the [`ship-or-kill`](../skills/ship-or-kill/SKILL.md) skill
- `research/interview-synthesis.md` and the [`user-research`](../skills/user-research/SKILL.md) skill

Use the skill if you have it installed; use the prompt if you do not, or if you want to adjust the wording.

---

## Categories

### [Problem Shaping](problem-shaping/)
Prompts for clarifying ambiguity, defining success criteria, and establishing the real scope of a problem. Use these before any building work, when you have an idea but aren't yet confident you're solving the right thing.

### [Prototyping](prototyping/)
Prompts to guide first-pass builds, explore parallel approaches, and course-correct when output veers off track. Use these to turn a shaped problem into a testable, minimal prototype.

### [Research](research/)
Prompts for synthesising interview notes, analysing the competitive landscape, and extracting Jobs-to-be-Done from qualitative data. Use these to process what you've learned without losing the nuance.

### [Evaluation](evaluation/)
Prompts for reviewing agent output critically and making structured ship-or-kill decisions. Use these to make sure what was built actually solves the user's problem, not just a version of it.
