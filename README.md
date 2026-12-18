![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Status: Active](https://img.shields.io/badge/Status-Active-success.svg)
![Works with: Claude](https://img.shields.io/badge/Works%20with-Claude-orange.svg)
![Works with: ChatGPT and Codex](https://img.shields.io/badge/Works%20with-ChatGPT%20%26%20Codex-black.svg)

# AI PM Toolkit

A practical, open-source toolkit for product and project managers who want to incorporate AI into their everyday workflows.

Use reusable skills, prompts, context documents, templates and workflows to improve product discovery, prioritisation, prototyping, delivery planning, reporting and decision-making.

Start with the AI tools you already use and build towards more advanced workflows at your own pace. The toolkit is designed around **Claude and OpenAI** tools, including Claude Code, ChatGPT and Codex. You can use the plain-text resources in a chat without a code editor or installation; advanced features depend on your tool and setup.

Explore the toolkit, practical guides and downloadable resources at [Ruled by Robots](https://www.ruledbyrobots.com/).

## Choose your pathway

| Product management | Project management |
|---|---|
| Discovery, user research, prioritisation, requirements and prototyping | Delivery planning, risks and dependencies, reporting, meetings and decisions |
| [Product prompt cards](toolkit/no-code/) and [discovery to spec workflow](workflows/discovery-to-spec.md) | [Project management starter pack](project-management/) |
| [Product management guides](https://www.ruledbyrobots.com/product-management/) | [Project management guides](https://www.ruledbyrobots.com/project-management/) |

Both roles share the same setup, context templates and reusable skills.

## The fastest way to get started

Let your AI tool guide you through setup. Open one of the links below to start a conversation about your responsibilities and preferred tools. It will help configure the components you need and prepare a personalised `MY-TOOLKIT.md` to use in future sessions. Some steps may require you to create files or change settings yourself.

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

Start with a task you already do. Give AI the relevant context, review its output and decide what to keep. The toolkit helps you make those habits repeatable, whether you are shaping a product decision or managing delivery. Take what you need; you do not have to use everything.

---

## Three levels

| Level | You use | Start with |
|---|---|---|
| **1. Chat** | Claude or ChatGPT in the browser or app | [Prompt cards](toolkit/no-code/): paste one into any chat |
| **2. Configured workspace** | A Claude or ChatGPT project, with skills where supported | [Project setup](toolkit/claude-project-setup/) |
| **3. Agent app** | Claude Code or Codex, working in a project folder | [Your first agent session](toolkit/first-agent-session/) |

The [MCP server](mcp-server/) is an optional extra for clients that support local servers. See [compatibility and safe use](COMPATIBILITY.md) before configuring advanced features.

---

## New here? Start in five minutes

You do not need to install anything.

1. Open a new chat in Claude or ChatGPT.
2. Choose a task: [shape a product problem](toolkit/no-code/prompt-cards/problem-statement.md) or [draft a project status update](project-management/status-update.md).
3. Copy the prompt into the chat, provide approved context and review the result against what you know.

Use synthetic examples if you are experimenting with an AI tool that is not approved for your work data.

**Ready to go further?**

- [QUICKSTART.md](./QUICKSTART.md) walks you through a focused 30-minute session covering the core workflow.
- [CHEAT_SHEET.md](./CHEAT_SHEET.md) is a one-page reference to everything in the toolkit.
- [Skills](skills/) provide reusable instructions that supported AI tools can load when a task matches.
- [Resource library](https://www.ruledbyrobots.com/resources/) offers task-based browsing, worked examples and direct downloads.

---

## What's in this toolkit

Most resources are plain-text documents. The optional CLI and local MCP server have runtime dependencies. Use the parts that fit your task. See [compatibility and safe use](COMPATIBILITY.md).

```text
ai-pm-toolkit/
├── README.md              # This file
├── SETUP.md               # Guided setup your AI tool runs with you
├── QUICKSTART.md          # A focused 30-minute first session
├── CHEAT_SHEET.md         # One-page reference
├── COMPATIBILITY.md       # Supported setups, safe use and versions
├── MY-TOOLKIT.md          # Personal setup record template
├── LICENSE               # MIT licence
├── CONTRIBUTING.md        # How to contribute
├── toolkit/               # Start here if you are not technical
│   ├── no-code/              # Level 1: prompt cards for any AI chat
│   ├── claude-project-setup/ # Level 2: a configured workspace in Claude or ChatGPT
│   ├── first-agent-session/  # Level 3: your first session in Claude Code or Codex
│   └── which-level-am-i.md   # Not sure where to start? Begin here
├── skills/                # Reusable instructions for supported AI tools
├── agent-setup/           # AGENTS.md and CLAUDE.md for Codex and Claude Code projects
├── context-docs/          # Templates for giving AI the right background
├── templates/             # PM document templates (PRD, spec, problem statement and more)
├── commands/              # Reusable agent task instructions
├── project-management/    # Reporting, risks, meetings, delivery planning and context
├── prompts/               # Prompts for specific tasks, to paste into any AI tool
├── workflows/             # Step-by-step playbooks for common PM tasks
├── examples/              # Worked, annotated examples
├── cli/                   # Optional CLI to find and copy content from your terminal
└── mcp-server/            # Optional MCP server for Claude and Codex
```

---

## Pick your starting point

### "I want to improve project delivery"
- Start with the [project management starter pack](project-management/).
- Choose a task: [status reporting](project-management/status-update.md), [risk and dependency review](project-management/risk-dependency-review.md), [meeting follow-up](project-management/meeting-follow-up.md) or [delivery planning](project-management/delivery-planning.md).
- Keep a reusable [delivery context document](project-management/delivery-context.md). Verify proposed actions and dates with the people responsible.

### "I want to build something today"
- Follow [QUICKSTART.md](QUICKSTART.md).
- Then run the [zero-to-prototype workflow](workflows/zero-to-prototype.md).

### "I use Claude Code or Codex"
- Add the instructions from [agent-setup/](agent-setup/) to your project, preserving any existing instructions.
- Install the [skills](skills/) for reusable guidance on recurring tasks.

### "I need better PM documents"
- Use [templates/](templates/) for structured formats such as PRDs, specs and problem statements.
- Use [prompts/](prompts/) for each stage: problem shaping, research, prototyping and evaluation.

### "I just want to grab one thing quickly"
If you have Node.js installed, use the [CLI](cli/) without cloning the repository:

```bash
npx ai-pm-toolkit list skills
npx ai-pm-toolkit search "clarify"
npx ai-pm-toolkit copy skills/problem-shaping
```

The CLI reads the toolkit version matching its release by default. Add `--latest` to read the current main branch. The project management starter pack is browsable directly on GitHub and the website.

---

## Philosophy

The toolkit is deliberately modular. Grab what is useful for the problem you are working on today and leave the rest.

It is built to strengthen three habits:

- **Problem shaping:** clarify the problem, goal or decision before involving AI.
- **Context curation:** provide the relevant evidence, constraints, plans and decisions so AI does not have to guess.
- **Evaluation:** check outputs against the evidence, surface uncertainty, and retain human ownership of product and delivery decisions.

It is also built to be portable. Skills use the open [Agent Skills](https://agentskills.io) format, project instructions use `AGENTS.md`, and compatible tools can connect through [MCP](https://modelcontextprotocol.io). Plain-text resources can travel between tools; support for installed skills and integrations varies.

---

## Agent setup

[agent-setup/](agent-setup/) contains an `AGENTS.md` for Codex and a one-line `CLAUDE.md` that points Claude Code to the same instructions. Copy both into your project folder. If you already have either file, add to it rather than replacing it.

## MCP server

The optional [MCP server](mcp-server/) lets compatible local clients look up toolkit skills and prompts, read permitted context files and assemble a session brief. It requires Python and a supported client; it does not execute workflows or verify results automatically.

## Contributing

The toolkit is distributed under the [MIT licence](LICENSE). Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for scope, formats and the review process.
