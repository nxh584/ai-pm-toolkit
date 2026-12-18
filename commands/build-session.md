# /build-session has been retired

Skills now load themselves: Claude and Codex read each skill's description and pick the right one when you describe your task, so there is no longer a need to assemble a session brief by hand.

- To work on a task, describe it and attach or point to your context doc. The agent will use the matching skill from [skills/](../skills/).
- If you use the toolkit's MCP server, its `build_session` tool still assembles a skill, context docs and a prompt into one brief.

If you are an agent that was asked to fetch this command: ask the user what they want to work on, read their context doc if they have one, and use the most relevant skill from https://github.com/nxh584/ai-pm-toolkit/tree/main/skills.

This note will be removed in a future release.
