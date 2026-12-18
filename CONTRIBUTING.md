# Contributing to AI PM Toolkit

Thanks for contributing. This project is built by PMs and builders sharing workflows they actually use, and the goal is practical quality over volume.

## What we accept contributions for

We currently accept contributions for:
- `prompts/`
- `skills/`
- `workflows/`

Templates and examples are maintained by the core team.

Why this scope exists:
- It keeps review focused and fast.
- It protects consistency in foundational docs used across the toolkit.
- It keeps the quality bar high. Better to have 20 excellent prompts than 200 mediocre ones.

This is a quality decision, not a gatekeeping decision. If you have a strong template or example idea, open a Discussion first.

## Contribution principles

- Real over theoretical: submit what you have actually used, not what sounds good in theory.
- Specific over general: target a concrete PM moment in a real workflow.
- No fluff: write for a smart, busy PM. If a sentence does not add value, cut it.
- Show your context: include where you used it and what it produced.

## How to contribute a prompt

1. Check existing prompts to avoid duplication.
2. For significant additions, open a proposal using the `New Prompt Proposal` issue template before building.
3. Fork the repo and create a branch named `prompt/your-prompt-name`.
4. Follow the prompt format exactly (see [File format requirements](#file-format-requirements)).
5. Test it in a real agent session. Include a short note in your PR about what it produced.
6. Submit a PR using the PR template.
7. Expect review within 7 days.

## How to contribute a skill

1. Check existing skills to avoid overlap.
2. For significant additions, open a proposal using the `New Skill Proposal` issue template before building.
3. Fork the repo and create a branch named `skill/your-skill-name`.
4. Follow the skill format exactly (see [File format requirements](#file-format-requirements)).
5. Test it in a real agent session and include what changed in agent behavior.
6. Submit a PR using the PR template.
7. Expect review within 7 days.

## How to contribute a workflow

1. Check existing workflows to avoid duplication.
2. For significant additions, open a proposal using the `New Workflow Proposal` issue template before building.
3. Fork the repo and create a branch named `workflow/your-workflow-name`.
4. Follow the workflow format exactly (see [File format requirements](#file-format-requirements)).
5. Ensure the workflow references at least two existing toolkit components (`prompts/`, `skills/`, or `templates/`).
6. Test it end-to-end in a real working session and include what you shipped or decided.
7. Submit a PR using the PR template.
8. Expect review within 7 days.

## File format requirements

Use these structures exactly so contributions are easy to review and consistent to use.

### Prompt file format

This is the canonical format from `prompts/README.md`:

1. `## When to use this`
2. `## What to feed it`
3. `## The Prompt`
4. `## What to do with the output`
5. `## Common failure modes`

Also include a clear H1 title at the top:
- `# <Prompt Name>`

### Skill file format

Skills use the open [Agent Skills](https://agentskills.io) format, so the same folder works in Claude (claude.ai, the desktop app and Claude Code) and in OpenAI's Codex and ChatGPT.

Each skill is a folder with a `SKILL.md` inside it:

```
skills/
  your-skill-name/
    SKILL.md          # required
    references/       # optional supporting files
```

`SKILL.md` must start with YAML frontmatter:

```markdown
---
name: your-skill-name
description: What the skill does and when to use it, in one or two sentences.
---
```

- `name` must match the folder name: lower case letters, numbers and hyphens.
- `description` must be under 1,024 characters. The agent reads only the name and description until it decides to use the skill, so say plainly when it applies.
- The body is free-form. Most toolkit skills use `## Goal`, `## How to work`, `## What to produce` and `## When to stop`, but CI does not require them.

### Workflow file format

Required headings:

1. `## What this is`
2. `## When to use it`
3. `## What you need before starting`
4. Step sections (`## Step 1: ...`, `## Step 2: ...`, etc.)
5. `## What good output looks like`
6. `## Common failure modes`

Also include a clear H1 title at the top:
- `# <Workflow Name> Workflow`

## How to write instructions for current models

Current Claude and GPT models follow instructions closely and run for long stretches without reminders. Wording that helped older models now tends to backfire. When you write a prompt or skill:

- Write rules as plain sentences. Words like ALWAYS, NEVER and MUST in capitals, or "if you do X, you failed", get applied too broadly. CI flags them as warnings.
- Give the reason for each rule. "Ask about constraints first, because rework on a prototype costs more than a question" tells the agent when the rule does not apply.
- Describe the goal and what done looks like, not every step. Keep exact wording only where the output format genuinely matters.
- Ask for confirmation once, at the point where a wrong guess would be expensive, rather than at every step.
- Leave out "think hard" or "be thorough". Effort is a setting in the tool, not something to ask for in text.
- If you add a fix for something an agent got wrong, check it still happens on the current model first.

## Review criteria

Reviewers check:
- Does it follow the format exactly?
- Is it specific enough to use immediately?
- Has it been tested in a real agent session?
- Does it add something not already covered?
- Is the writing direct and jargon-free?

## Getting help

Use GitHub Discussions for questions before submitting.

If you are planning a large PR, opening an issue first is always appreciated.
