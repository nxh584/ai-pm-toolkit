# Skills

Skills change how your AI agent approaches a piece of product work, not just what it produces.

By default, most agents are tuned to be agreeable and fast. That is fine for many tasks, but in product work a fast, agreeable agent will happily build the wrong thing well. A skill gives the agent a specific way of working for a PM moment: shaping a problem, checking context, prototyping, reviewing output, making a ship-or-kill call, or synthesising research.

Each skill is a folder with a `SKILL.md` file, in the open [Agent Skills](https://agentskills.io) format. The same folder works in:

- **Claude:** claude.ai, the Claude desktop app and Claude Code
- **OpenAI:** Codex, and ChatGPT where your plan offers skills

You do not need to load skills by hand. The agent reads each skill's short description and uses the right one when your request matches. You can also ask for one by name.

---

## Available skills

| Skill | Use it when |
|---|---|
| [`problem-shaping`](problem-shaping/SKILL.md) | You have a vague request or idea and need a clear problem statement before any solution |
| [`context-curation`](context-curation/SKILL.md) | You are starting work and want to check what the agent knows, and what it is guessing |
| [`prototyping`](prototyping/SKILL.md) | You are ready for a first version that tests the core idea |
| [`evaluation`](evaluation/SKILL.md) | You want an honest review of output against the problem it was meant to solve |
| [`ship-or-kill`](ship-or-kill/SKILL.md) | You need a firm decision on a piece of work, and a decision log |
| [`user-research`](user-research/SKILL.md) | You have raw interviews, tickets or notes to synthesise |

---

## How to install

### claude.ai and the Claude desktop app

1. Download the skill folder you want (for example `problem-shaping/`) and zip it.
2. In Claude, open **Customize**, then **Skills**, and choose to upload a skill.
3. Upload the zip and make sure the skill is turned on.

Skills need code execution to be turned on in your Claude settings. On a Team or Enterprise plan, an owner may need to enable skills first.

Skills you turn on here also load in Claude Code when you sign in with the same account.

### Claude Code

Copy the skill folders into one of these:

- `.claude/skills/` in your project, to use them in that project
- `~/.claude/skills/` to use them everywhere

Run a skill by name with `/problem-shaping`, or just describe what you want.

### Codex

Copy the skill folders into one of these:

- `.agents/skills/` in your project, to use them in that project
- `~/.agents/skills/` to use them everywhere

Run a skill by name with `$problem-shaping`, or just describe what you want.

### ChatGPT

If your ChatGPT plan offers skills, upload the same folders there. If it does not, the [prompt cards](../toolkit/no-code/prompt-cards/) give you the same workflows as text you can paste into any chat.

---

## Skills, prompts and prompt cards

- **Skills** are installed once and picked up automatically. Best when you use Claude or OpenAI tools regularly.
- **Prompts** in [`prompts/`](../prompts/) are longer, editable prompts for a specific task. Paste one into any AI tool.
- **Prompt cards** in [`toolkit/no-code/prompt-cards/`](../toolkit/no-code/prompt-cards/) are the simplest option: one card, one conversation, any tool.

The slash commands that used to live in `commands/` are now part of these skills. See [`commands/README.md`](../commands/README.md) for the mapping.
