# MCP Server

The AI PM Toolkit MCP server makes the toolkit available as tools inside Claude and OpenAI's agent apps. Your agent can look up the right skill or prompt, read your context docs from your project folder, and assemble a complete session brief in one call.

The server reads context files at paths supplied by the client. It does not execute toolkit workflows or automatically validate results. Use only approved project folders and review client permissions.

The server runs on your own computer, so it is for technical users for now. If you would rather not run anything locally, install the [skills](../skills/) directly: they give you most of the same benefit.

---

## What it does

| Tool | What it does |
|---|---|
| `list_toolkit` | Lists the toolkit's prompts, skills, workflows and templates with a one-line description of each |
| `get_skill` | Loads a skill, for tools where the skills are not installed |
| `get_prompt` | Loads a specific prompt by category and name |
| `get_context` | Reads your context doc (`my`, `user`, `product` or `project`) from your project folder |
| `build_session` | Combines a skill, your context docs and a prompt into one session brief |

Each tool's description tells the agent when to use it, so you do not need to explain the tools in your `AGENTS.md` or `CLAUDE.md`.

---

## Works with

- **Claude Code**, in the terminal or the Claude desktop app
- **The Claude desktop app** (chat)
- **Codex**, in its app, the terminal or an editor extension
- **The ChatGPT desktop app**, which shares Codex's MCP settings

claude.ai in the browser can only connect to MCP servers hosted on the internet, so it cannot use this local server.

---

## Install

You need Python 3.10 or later.

The quickest route is the setup script, which installs the server, checks it runs, and prints the exact commands for your tools:

```bash
cd mcp-server
./scripts/setup.sh
```

Or install it yourself, with `uv` (recommended) or `pip`:

```bash
cd mcp-server
uv pip install -e .     # or: pip install -e .
```

This adds a command called `ai-pm-toolkit-mcp`. Check it works:

```bash
ai-pm-toolkit-mcp --help
```

If you installed into a virtual environment, use the full path to the command in the steps below, for example `/path/to/mcp-server/.venv/bin/ai-pm-toolkit-mcp`. Run `which ai-pm-toolkit-mcp` (macOS and Linux) or `where ai-pm-toolkit-mcp` (Windows) to find it.

---

## Connect it

### Claude Code

```bash
claude mcp add --scope user ai-pm-toolkit -- ai-pm-toolkit-mcp
```

`--scope user` makes the server available in every project. Leave it out to add it to the current project only. Run `/mcp` inside Claude Code to check it is connected.

### Codex and the ChatGPT desktop app

```bash
codex mcp add ai-pm-toolkit -- ai-pm-toolkit-mcp
```

This writes the server to `~/.codex/config.toml`, which Codex and the ChatGPT desktop app both read. To edit the file by hand instead:

```toml
[mcp_servers.ai-pm-toolkit]
command = "ai-pm-toolkit-mcp"
```

### Claude desktop app

1. Open **Settings**, then **Developer**, then **Edit Config**. This opens `claude_desktop_config.json`.
2. Add the server:

```json
{
  "mcpServers": {
    "ai-pm-toolkit": {
      "command": "ai-pm-toolkit-mcp"
    }
  }
}
```

3. Save the file and restart the app.

---

## Try it

Ask your agent:

> List what the AI PM Toolkit offers.

It should call `list_toolkit` and show the skills, prompts, workflows and templates. Then try:

> Read my context doc from /path/to/my/project and help me shape this problem: [your problem].

---

## Where it looks for context docs

`get_context` checks these places in your project folder, in order:

1. `context-docs/<type>-context.md`
2. `<type>-context.md` in the project root

`<type>` is `my`, `user`, `product` or `project`. The guided setup ([SETUP.md](../SETUP.md)) creates `my-context.md` in your project root. For the fuller user, product and project docs, start from the templates in [`context-docs/`](../context-docs/).

---

## Troubleshooting

**`command not found: ai-pm-toolkit-mcp`**
The server is not installed in the Python environment your tool is using. Reinstall it, or use the full path to the command when connecting it.

**The server does not appear in my tool**
- Claude Code: run `claude mcp list` and `/mcp` to see its status.
- Codex: run `codex mcp list`, and check `~/.codex/config.toml` uses `mcp_servers` with an underscore.
- Claude desktop app: check the JSON is valid (a trailing comma will stop it loading) and restart the app.

**`ImportError` or the server exits straight away**
The server supports version 1 of the MCP Python SDK. Reinstall with `pip install -e .` so the right version is used.
