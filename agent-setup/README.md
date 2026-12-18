# Agent setup

These files change how Claude Code and Codex behave in a project, so they work as a product thinking partner rather than a generic assistant.

| File | Read by | What it does |
|---|---|---|
| [`AGENTS.md`](AGENTS.md) | Codex | The instructions themselves |
| [`CLAUDE.md`](CLAUDE.md) | Claude Code | One line that pulls in `AGENTS.md`, so both tools follow the same instructions |

Keeping the instructions in one file means you only edit them once.

## How to use them

Copy both files into the root of your project folder.

**If your project already has an `AGENTS.md` or `CLAUDE.md`, do not overwrite it.** Add the contents of this `AGENTS.md` to the end of your existing one, and add the line `@AGENTS.md` to your existing `CLAUDE.md` if it is not there already.

You do not need an IDE for either tool. Claude Code runs in a terminal, in the Claude desktop app and on the web; Codex runs in its own app, in a terminal and in the cloud.

## What these files deliberately leave out

- **Code structure and folder descriptions.** The agent can read the files itself, and descriptions go stale.
- **Emphatic rules in capitals.** Current models follow instructions closely and over-apply rules shouted in capitals, such as "always" or "never" in upper case. Each rule here is a plain sentence with its reason.
- **Step-by-step procedures.** Those live in the [skills](../skills/), which the agent loads when a task needs them.

If something truly must never happen, such as deleting files or pushing code, use your tool's permission settings rather than a sentence in this file. A sentence is guidance; a permission setting is enforced.

## Using claude.ai or ChatGPT instead

These files are for agent apps that work in a project folder. In claude.ai, use a [Claude Project](../toolkit/claude-project-setup/) with the same guidance in its instructions. In ChatGPT, use the [prompt cards](../toolkit/no-code/prompt-cards/).
