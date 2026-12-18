# Your first agent session

This guide assumes you have never used Claude Code or Codex before. Follow the steps in order.

## Step 1: Choose and install your agent app

Pick the one that matches the AI you already pay for:

- **Claude Code**, if you use Claude. Download the Claude desktop app from [claude.ai/download](https://claude.ai/download), sign in, and open Claude Code from inside the app.
- **Codex**, if you use ChatGPT. Download the Codex app from [openai.com/codex](https://openai.com/codex) and sign in with your ChatGPT account.

Both also run in a terminal if you prefer, but you do not need to.

## Step 2: Download the starter project

Go to the [toolkit's GitHub page](https://github.com/nxh584/ai-pm-toolkit). Click the green **Code** button, then **Download ZIP**.

Unzip it somewhere easy to find. Inside, find the folder `toolkit/first-agent-session/starter-project/`. You can move this folder anywhere you like, for example your Documents folder.

It contains three things:

- `project-context.md`: where you describe your problem
- `AGENTS.md` and `CLAUDE.md`: instructions that make the agent work as a product thinking partner. You do not need to edit these.

## Step 3: Describe your problem

Open `project-context.md` in any text editor (TextEdit, Notepad or similar) and fill in:

- who you are building for
- what problem you are solving
- what good would look like

A few honest sentences under each heading is plenty. Save the file.

## Step 4: Open the starter project in your agent app

In Claude Code or Codex, choose to open a folder or start a new project, and select the `starter-project` folder.

The app may ask whether you trust the folder or allow it to edit files. Inspect the folder first and grant only the permissions needed for your test. Use synthetic data and an isolated workspace; review proposed changes before approving them.

## Step 5: Start the session

Type this:

```text
Read project-context.md. Tell me in two sentences what you understand the problem to be, then ask me the one question that would most change what you build.
```

The agent will read your file, play back the problem, and ask a question. That is it working as intended: it is checking the problem before building. Answer the question.

When it proposes a plan, check it makes sense and tell it to go ahead. It will then build a first version, usually a simple web page you can open in your browser. It will tell you which file to open.

## Step 6: Review what came out

Open what it built and try it. Then type:

```text
Does this solve the problem in project-context.md, or does it just technically work? What would a real user run into first? What's the most important thing to change?
```

The answer often tells you more about what to fix than looking at the output yourself.

## Step 7: Improve it once

Reply with:

```text
Make the most important change you identified. Tell me what you changed and why.
```

You have now completed one full loop: describe, build, review, improve. This loop is the core of AI-native product work, and everything else in the toolkit builds on it.

## Next steps

- Install the [skills](../../skills/) so the agent uses the right approach automatically. The skills README explains where they go for Claude Code and Codex.
- Use the same `AGENTS.md` and `CLAUDE.md` in your real projects. See [agent-setup/](../../agent-setup/).
- If you are comfortable with a terminal, the [MCP server](../../mcp-server/) connects the agent directly to the whole toolkit.
