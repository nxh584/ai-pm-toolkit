# AI PM Toolkit: cheat sheet

Everything in the toolkit on one page. Works with Claude (claude.ai, the desktop app and Claude Code) and OpenAI (ChatGPT and Codex).

---

## Skills

Install once and the AI uses the right one when your request matches. You can also ask for one by name: `/problem-shaping` in Claude Code, `$problem-shaping` in Codex. See [skills/README.md](./skills/README.md) for installation.

| Skill | Use it when |
|---|---|
| [`problem-shaping`](./skills/problem-shaping/SKILL.md) | You have a vague request and need a clear problem statement |
| [`context-curation`](./skills/context-curation/SKILL.md) | You want to check what the AI knows and what it is guessing |
| [`prototyping`](./skills/prototyping/SKILL.md) | You are ready for a first version that tests the idea |
| [`evaluation`](./skills/evaluation/SKILL.md) | You want an honest review of output against the problem |
| [`ship-or-kill`](./skills/ship-or-kill/SKILL.md) | You need a firm decision and a decision log |
| [`user-research`](./skills/user-research/SKILL.md) | You have raw interviews, tickets or notes to synthesise |

---

## Prompts by stage

Copy a prompt into any AI conversation, or use `npx ai-pm-toolkit copy <path>`.

### Problem shaping
| File | When to use it |
|---|---|
| [`clarify-ambiguity`](./prompts/problem-shaping/clarify-ambiguity.md) | Your problem feels vague and you are not sure where to start |
| [`define-success`](./prompts/problem-shaping/define-success.md) | You have a goal but no concrete measure of success |
| [`extract-constraints`](./prompts/problem-shaping/extract-constraints.md) | You need to separate hard constraints from preferences |

### Research
| File | When to use it |
|---|---|
| [`interview-synthesis`](./prompts/research/interview-synthesis.md) | You have a raw transcript or notes to make sense of |
| [`jtbd-extraction`](./prompts/research/jtbd-extraction.md) | You want the job behind a feature request or complaint |
| [`competitor-analysis`](./prompts/research/competitor-analysis.md) | You need a quick view of how competitors handle a feature |

### Prototyping
| File | When to use it |
|---|---|
| [`first-pass-build`](./prompts/prototyping/first-pass-build.md) | You are ready for a first prototype |
| [`parallel-approaches`](./prompts/prototyping/parallel-approaches.md) | The problem is clear but the approach is not |
| [`course-correct`](./prompts/prototyping/course-correct.md) | The first version runs but misses the mark |

### Evaluation
| File | When to use it |
|---|---|
| [`review-output`](./prompts/evaluation/review-output.md) | You want a structured critique before deciding next steps |
| [`ship-or-kill`](./prompts/evaluation/ship-or-kill.md) | You need to decide whether something should continue |

---

## Prompt cards

The simplest option: paste one card into any chat for a guided conversation. See [toolkit/no-code/prompt-cards/](./toolkit/no-code/prompt-cards/).

Problem statement, user research synthesis, PRD draft, prioritisation pressure test, stakeholder prep, ship or kill, competitor analysis, weekly reflection.

---

## Templates

| Template | What it is for |
|---|---|
| [`problem-statement`](./templates/problem-statement.md) | A clear definition of what you are solving and why |
| [`prd`](./templates/prd.md) | A full product requirements document |
| [`spec`](./templates/spec.md) | A lightweight feature spec |
| [`discovery-brief`](./templates/discovery-brief.md) | Framing before a discovery sprint |
| [`user-research-synthesis`](./templates/user-research-synthesis.md) | Organising what you learned from research |
| [`launch-checklist`](./templates/launch-checklist.md) | Pre-launch readiness |
| [`retrospective`](./templates/retrospective.md) | A session or sprint retro |

---

## Context docs

Fill these in once and give them to the AI at the start of a session, or keep them in your project. Good context makes the biggest difference to output.

| File | What it captures |
|---|---|
| [`user-context.md`](./context-docs/user-context.md) | Who your users are, what they do and what they struggle with |
| [`product-context.md`](./context-docs/product-context.md) | What the product does, its constraints, and what you have already tried |
| [`project-context.md`](./context-docs/project-context.md) | Scope, success criteria and what is out of scope for one piece of work |

> [!TIP]
> You do not need to fill in every field. Three or four specific, real observations beat ten vague ones.

---

## Workflows

| Workflow | When to use it |
|---|---|
| [`zero-to-prototype`](./workflows/zero-to-prototype.md) | Starting from a problem with nothing built yet |
| [`discovery-to-spec`](./workflows/discovery-to-spec.md) | Turning discovery into a spec ready for development |
| [`ship-or-kill`](./workflows/ship-or-kill.md) | Deciding whether to continue or cut a feature |
| [`weekly-pm-routine`](./workflows/weekly-pm-routine.md) | A weekly rhythm for working with AI |

---

## Agent setup (Claude Code and Codex)

Copy both files from [`agent-setup/`](./agent-setup/) into your project folder. If either already exists, add to it rather than replacing it.

| File | Read by |
|---|---|
| `AGENTS.md` | Codex |
| `CLAUDE.md` | Claude Code (it points to `AGENTS.md`) |

---

## CLI

If you have Node.js, you can find and copy toolkit content without downloading the repo:

```bash
npx ai-pm-toolkit list skills
npx ai-pm-toolkit search "problem"
npx ai-pm-toolkit copy skills/problem-shaping
npx ai-pm-toolkit copy prompts/problem-shaping/clarify-ambiguity
npx ai-pm-toolkit copy templates/prd
```

---

## Quick recipes

### "I need to define a problem clearly"
With skills installed, say "Help me shape this problem: [your description]". Without them, paste the [problem statement card](./toolkit/no-code/prompt-cards/problem-statement.md).

### "I need to write a PRD fast"
Share your [`project-context.md`](./context-docs/project-context.md) and paste the [PRD draft card](./toolkit/no-code/prompt-cards/prd-draft.md).

### "I have research notes and need to make sense of them"
Paste your notes and say "Synthesise this research". The `user-research` skill handles it, or paste the [interview synthesis prompt](./prompts/research/interview-synthesis.md).

### "The output isn't good enough. What do I improve?"
Ask "Does this solve the problem we defined, and what's missing?" The `evaluation` skill will find the gaps. It is usually missing context or scope that was too broad.

### "I want a well-grounded session from scratch"
Put your context docs in your project folder (or your Claude or ChatGPT project), install the skills, and describe what you are working on.

---

## Core principles

- **Precise problems get better output.** Fuzzy problems produce confident but wrong answers.
- **Context is the main lever.** If the AI makes bad assumptions, your context was probably missing something.
- **The first output is a starting point.** Review it, note what is off, and iterate.
- **Narrow scope on purpose.** One clear problem per session beats three at once.
- **Skills shape how the AI works,** not just what it produces.
