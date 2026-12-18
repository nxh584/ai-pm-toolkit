# Compatibility and safe use

Choose the simplest setup that suits your task and your organisation's approved tools.

| Resource | Chat (Claude or ChatGPT) | Configured project | Agent app (Claude Code or Codex) |
| --- | --- | --- | --- |
| Prompt cards, templates and workflows | Paste text | Reuse text with project context | Read the files |
| Context | Share relevant excerpts | Add approved files and instructions | Read permitted project files |
| Skills | If supported and enabled | If supported and enabled | Install in the relevant skill directory |
| Project instructions | Use text in conversation | Project instructions | AGENTS.md and CLAUDE.md |
| CLI | Optional, requires a local Node.js environment | Optional | Optional |
| Local MCP | Only clients that support local servers | Client-dependent | Optional Python server |

The resources are designed around Claude and OpenAI tools. Other text-capable tools may work with the plain-text resources. Features, UI labels, account limits and permissions can change. See [Claude skills](https://support.claude.com/en/articles/12512176-what-are-skills), [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) and [Codex availability](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

## Before using real work information

- Use approved tools, accounts and storage. Keep confidential work data separate from portable generic prompts and methods.
- Share the minimum necessary information. Use synthetic examples when experimenting.
- Check citations, evidence, calculations and assumptions before acting.
- Review proposed file changes, communications and consequential actions. Treat prototypes as experiments and obtain appropriate engineering review before production.
- Check context regularly and mark uncertainty.

## Versions

Guided setup and website prompt cards read the current main branch. The CLI fetches the release matching its own version by default; use `--latest` deliberately to read main. Local skill folders and MCP installations may need updating separately. Record the revision or review date in MY-TOOLKIT.md and retest key tasks after an update.
