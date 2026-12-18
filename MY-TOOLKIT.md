# My AI PM Toolkit

This file describes [PM NAME]'s AI PM Toolkit setup. Read it at the start of a session. It tells you what is set up, where their context lives, and which part of the toolkit fits which task. When they describe what they want to do, pick the right part yourself rather than asking them to name a skill or prompt.

---

## What is set up

- **Tool:** [Claude / Claude Code / ChatGPT / Codex]
- **Context doc:** [Location of my-context.md, or "paste at the start of a session"]
- **Skills:** [Installed skills and where, or "not installed"]
- **Project instructions:** [AGENTS.md and CLAUDE.md in the project folder, or "not set up"]
- **Claude or ChatGPT project:** [Project name, or "not set up"]
- **Prompt cards:** [Chosen cards with links, or "not set up"]
- **MCP server:** [Connected to which tools, or "not set up"]

---

## About their work

- **Product:** [What they are working on]
- **Main PM work:** [What takes most of their time]
- **Wants to get better at:** [The one thing they most want help with]

---

## Which part to use

Read their context doc before any substantial task, because it holds what you need to know about their users and product.

If the skills are installed in this tool, use them directly. If not, fetch the skill from the address shown and follow it.

| When they want to | Use | If the skill is not installed |
|---|---|---|
| Sharpen a vague problem or write a problem statement | `problem-shaping` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/problem-shaping/SKILL.md |
| Check what context is missing before starting | `context-curation` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/context-curation/SKILL.md |
| Build or prototype something | `prototyping` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/prototyping/SKILL.md |
| Review output or a draft | `evaluation` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/evaluation/SKILL.md |
| Decide whether to ship, iterate or stop | `ship-or-kill` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/ship-or-kill/SKILL.md |
| Synthesise user research | `user-research` skill | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/skills/user-research/SKILL.md |
| Write a PRD | PRD draft prompt card | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/toolkit/no-code/prompt-cards/prd-draft.md |
| Pressure-test a prioritisation call | Prioritisation prompt card | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/toolkit/no-code/prompt-cards/prioritisation-pressure-test.md |
| Prepare for a stakeholder conversation | Stakeholder prep prompt card | https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/toolkit/no-code/prompt-cards/stakeholder-prep.md |

For anything else, look through the prompts at https://github.com/nxh584/ai-pm-toolkit/tree/main/prompts, or call the MCP server's `list_toolkit` tool if it is connected, and use the closest match.

---

## Maintaining context

Review context when goals, evidence or constraints change. Keep approved work information in its authorised environment; store reusable methods separately where permitted. Check that the AI actually used the relevant evidence before acting. Record pending setup steps and the toolkit version or date reviewed.

## Changing the setup

To add or change parts of the toolkit, the PM can say "Re-run my toolkit setup". Fetch https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/SETUP.md and start a fresh setup conversation.
