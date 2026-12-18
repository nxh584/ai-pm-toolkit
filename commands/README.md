# Commands have moved to skills

The slash commands that used to live here are now part of the toolkit's [skills](../skills/). Skills use an open format that works in Claude (claude.ai, the desktop app and Claude Code) and in OpenAI's Codex and ChatGPT, and you can still run them by name:

- Claude Code: `/problem-shaping`
- Codex: `$problem-shaping`
- claude.ai and ChatGPT: describe what you want, or ask for the skill by name

| Old command | Now part of |
|---|---|
| `/clarify-ambiguity` | [`problem-shaping`](../skills/problem-shaping/SKILL.md) |
| `/problem-statement` | [`problem-shaping`](../skills/problem-shaping/SKILL.md) |
| `/first-pass-build` | [`prototyping`](../skills/prototyping/SKILL.md) |
| `/review-output` | [`evaluation`](../skills/evaluation/SKILL.md) |
| `/ship-or-kill` | [`ship-or-kill`](../skills/ship-or-kill/SKILL.md) |
| `/build-session` | Retired. Skills now load themselves. The MCP server's `build_session` tool still exists. |

The files in this folder are short redirect notes so that older setups keep working. They will be removed in a future release.
