![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Status: Active](https://img.shields.io/badge/Status-Active-success.svg)
![Works with: Claude](https://img.shields.io/badge/Works%20with-Claude-orange.svg)
![Works with: ChatGPT and Codex](https://img.shields.io/badge/Works%20with-ChatGPT%20%26%20Codex-black.svg)

# AI PM Toolkit

A practical toolkit for product managers who want to work well with AI. It gives you skills, prompts, templates, context documents and workflows that take you from a fuzzy problem to a working prototype, without needing to write code yourself.

The toolkit works with **Claude** (claude.ai, the Claude desktop app and Claude Code) and **OpenAI** (ChatGPT and Codex). You do not need a code editor for any of it.

## The fastest way to get started

Let your AI tool set this up for you. Open one of the links below and it will ask you a few questions, set up the parts that suit how you work, and create a personalised `MY-TOOLKIT.md` you can use to start any future session.

**[Set up with Claude](https://claude.ai/new?q=Read+https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/SETUP.md+and+help+me+set+up+the+AI+PM+Toolkit)**

**[Set up with ChatGPT](https://chatgpt.com/?q=Read+https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/SETUP.md+and+help+me+set+up+the+AI+PM+Toolkit)**

Using Claude Code or Codex? Paste this into a session:

```
Read https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/SETUP.md and help me set up the AI PM Toolkit.
```

Prefer to set things up yourself? See [QUICKSTART.md](./QUICKSTART.md).

---

## Where to start

Not sure where to begin? [toolkit/which-level-am-i.md](toolkit/which-level-am-i.md) asks a few questions and points you to the right starting point.

There is a shift under way in product management. The old cycle of writing specs, handing them off and waiting for reviews is giving way to something faster: PMs who shape problems precisely, give AI the right context, and judge its output critically. This toolkit helps you build those habits into your daily work. Take what you need; you do not have to use everything. It is a living toolkit and will keep changing as the tools do.

---

## Three levels

| Level | You use | Start with |
|---|---|---|
| **1. Chat** | Claude or ChatGPT in the browser or app | [Prompt cards](toolkit/no-code/): paste one into any chat |
| **2. Configured workspace** | A Claude or ChatGPT project, with skills | [Project setup](toolkit/claude-project-setup/) |
| **3. Agent app** | Claude Code or Codex, working in a project folder | [Your first agent session](toolkit/first-agent-session/) |

The [MCP server](mcp-server/) is an optional extra for technical users at level 3.

---

## New here? Start in five minutes

You do not need to install anything.

1. Open a new chat in Claude or ChatGPT.
2. Open the [problem statement prompt card](toolkit/no-code/prompt-cards/problem-statement.md) and copy the prompt.
3. Paste it in and describe a real problem you are working on. Let the AI ask you questions.

That is it. You have just turned your AI tool into a structured product thinking partner.

**Ready to go further?**

- [QUICKSTART.md](./QUICKSTART.md) walks you through a focused 30-minute session covering the core workflow.
- [CHEAT_SHEET.md](./CHEAT_SHEET.md) is a one-page reference to everything in the toolkit.
- [skills/](./skills/) can be installed once in Claude, ChatGPT or Codex, so the AI uses the right approach automatically.

---

## What's in this toolkit

Most resources are plain-text documents. The optional CLI and local MCP server have runtime dependencies. Use the parts that fit your task. See [compatibility and safe use](COMPATIBILITY.md).

```text
ai-pm-toolkit/
├── README.md              # This file
├── SETUP.md               # Guided setup your AI tool runs with you
├── QUICKSTART.md          # A focused 30-minute first session
├── CHEAT_SHEET.md         # One-page reference
├── CONTRIBUTING.md        # How to contribute
├── toolkit/               # Start here if you are not technical
│   ├── no-code/              # Level 1: prompt cards for any AI chat
│   ├── claude-project-setup/ # Level 2: a configured workspace in Claude or ChatGPT
│   ├── first-agent-session/  # Level 3: your first session in Claude Code or Codex
│   └── which-level-am-i.md   # Not sure where to start? Begin here
├── skills/                # Install once; the AI uses them when a task matches
├── agent-setup/           # AGENTS.md and CLAUDE.md for Codex and Claude Code projects
├── context-docs/          # Templates for giving AI the right background
├── templates/             # PM document templates (PRD, spec, problem statement and more)
├── prompts/               # Prompts for specific tasks, to paste into any AI tool
├── workflows/             # Step-by-step playbooks for common PM tasks
├── examples/              # Worked, annotated examples
├── cli/                   # Optional CLI to find and copy content from your terminal
└── mcp-server/            # Optional MCP server for Claude and Codex
```

---

## Project management

If you manage delivery, use the [project management starter pack](project-management/) for status updates, risks and dependencies, meeting follow-up, planning and project context. The shared setup and skills work for product and project roles.

## Pick your starting point

### "I want to build something today"
- Follow [QUICKSTART.md](QUICKSTART.md).
- Then run the [zero-to-prototype workflow](workflows/zero-to-prototype.md).

### "I use Claude Code or Codex"
- Copy [agent-setup/](agent-setup/) into your project folder so the agent works as a PM collaborator by default.
- Install the [skills](skills/) so it picks the right approach for each task.

### "I need better PM documents"
- Use [templates/](templates/) for structured formats such as PRDs, specs and problem statements.
- Use [prompts/](prompts/) for each stage: problem shaping, research, prototyping and evaluation.

### "I just want to grab one thing quickly"
No download needed. Use the CLI:

```bash
npx ai-pm-toolkit list skills
npx ai-pm-toolkit search "clarify"
npx ai-pm-toolkit copy skills/problem-shaping
```

---

## Philosophy

The toolkit is deliberately modular. Grab what is useful for the problem you are working on today and leave the rest.

It is built to strengthen three habits:

- **Problem shaping:** being precise about what you are trying to solve before involving AI.
- **Context curation:** giving AI the background it needs so it does not have to guess.
- **Evaluation:** judging AI output critically and iterating towards something useful.

It is also built to be portable. Skills use the open [Agent Skills](https://agentskills.io) format, project instructions use `AGENTS.md`, and tools connect through [MCP](https://modelcontextprotocol.io). These are open standards, so your toolkit is not locked to one provider.

---

## Agent setup

[agent-setup/](agent-setup/) contains an `AGENTS.md` for Codex and a one-line `CLAUDE.md` that points Claude Code to the same instructions. Copy both into your project folder. If you already have either file, add to it rather than replacing it.

## MCP server

The optional [MCP server](mcp-server/) connects Claude Code, the Claude desktop app, Codex and the ChatGPT desktop app directly to the toolkit, so the agent can look up skills and prompts and read your context docs for you. It runs on your own computer, so it is aimed at technical users for now.

## Contributing

The toolkit is distributed under the [MIT licence](LICENSE). Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for scope, formats and the review process.
