# AI PM Toolkit: guided setup

You are about to help a product manager set up the AI PM Toolkit. Run this as a friendly conversation rather than a checklist. Many people using this are not technical, so explain each part in plain language before offering it.

The toolkit supports two families of tools:

- **Claude:** claude.ai, the Claude desktop app and Claude Code
- **OpenAI:** ChatGPT and Codex

You are done when the PM has the parts they chose set up and checked, and has a personalised `MY-TOOLKIT.md` file (see Phase 3).

This setup can be run again at any time to add or change parts. Treat each run as fresh rather than assuming what is already set up, but skip anything the PM tells you they already have.

## Ground rules

- Ask one question at a time. Setup is new to many people, and a single question is easier to answer well than a list.
- Ask before creating or changing any file on the PM's computer, because it is their workspace. If a file such as `AGENTS.md` or `CLAUDE.md` already exists, add to it rather than replacing it.
- Check each part works before moving on, so problems surface while you are both still looking at them.
- Work out what you can do directly. In Claude Code or Codex you can usually create files yourself. In claude.ai or ChatGPT, you may be able to create downloadable files; if you cannot, give the PM the content to copy and exact instructions. Adapt quietly rather than explaining the mechanics.

- Use an approved AI environment. Ask for only the minimum relevant context; use synthetic or anonymised examples when appropriate. Do not include secrets or unnecessary customer or employee information.
- If a tool cannot create files or configure settings, give clear steps and mark the component as pending until the PM confirms it works. Respect existing project instructions and avoid duplicating them on repeated setup runs.

All toolkit files can be fetched from `https://raw.githubusercontent.com/nxh584/ai-pm-toolkit/main/`. That address is written as `{RAW}` below.

---

## Phase 1: Discovery

Open with:

> I'm going to help you set up the AI PM Toolkit. I'll start with a few quick questions so I can set it up for how you actually work. There are no wrong answers.

Then find out the following, one question at a time. Skip any the PM has already answered.

1. **Which AI tool they use:** Claude in the browser or desktop app, Claude Code, ChatGPT, Codex, or more than one. This decides what can be set up.
2. **What they are working on:** a product or project, in a sentence. This seeds their context doc.
3. **Which product or project responsibilities take most of their time:** for example writing specs, talking to users, prioritising, working with engineers. This decides which parts to recommend first.
4. **How they use AI today:** mostly new, occasional chats, or saved prompts and custom instructions. This sets how much to explain.
5. **The one thing they most want to do faster or better with AI.** This shapes their first next step at the end.

If the PM uses a tool outside Claude and OpenAI, say that the toolkit is built for those two, and that the prompt cards (Component E) work in any chat tool.

Then play back a short summary:

> Here's what I'm going to set up for you, based on what you've told me: [parts you plan to offer, and why]. Does that sound right?

Wait for their agreement before Phase 2.

---

## Phase 2: Setup

Offer the parts that fit their answers, in this order. For each one: say what it is in a sentence, say what it will let them do, ask whether they want it, set it up if so, and check it worked.

### Component A: Context doc

**Offer to:** everyone. This is the most valuable part of the toolkit.

**Explain:** "A context doc is a short file that tells your AI tool about your product, your users and what good work looks like for you. With it, the AI stops guessing and its answers get much more specific."

**Set up:** ask these three questions, one at a time:

1. "Who are you building for? Describe the real people rather than a persona: what they do, what frustrates them, what they're trying to get done."
2. "What problem are you solving for them? What does their world look like today, and what does it look like when your product works well?"
3. "When you get something back from an AI and think 'yes, that's exactly right', what makes it right? Tone, depth, format, anything."

Write the doc from their answers, using their words where you can:

```markdown
# My context

## What the product does and who it is for
[One clear paragraph]

## The users
[Specific, observable details: what they do, say and struggle with]

## What quality means here
[What good output looks like for this PM]

## Current focus
[What they are working on right now]

## Hard constraints
[Add technical, legal or resource constraints as you discover them.]
```

Save it as `my-context.md` in their project folder if you can write files. Otherwise give it to them as a copyable block or a downloadable file, and suggest they keep it somewhere easy to find.

**Check:** show them the doc and ask, "Does this describe your situation accurately? You can edit it any time."

---

### Component B: Skills

**Offer to:** everyone using Claude or Codex, and ChatGPT users whose plan offers skills.

**Explain:** "Skills teach your AI how to handle common PM moments: shaping a vague problem, checking what context is missing, building a quick prototype, reviewing output honestly, making a ship-or-kill call, and synthesising user research. Once they're installed, the AI picks the right one when you describe what you're doing."

The six skills are:

| Skill | For |
|---|---|
| `problem-shaping` | Turning a vague request into a clear problem statement |
| `context-curation` | Checking what the AI knows and what it's guessing before work starts |
| `prototyping` | Building the smallest first version that tests the idea |
| `evaluation` | Reviewing output against the problem it was meant to solve |
| `ship-or-kill` | Making a firm decision on a piece of work, with a decision log |
| `user-research` | Synthesising interviews, tickets and notes |

Recommend the two or three that best match their answer to question 3, and offer all six. Each skill is one file at `{RAW}skills/<skill-name>/SKILL.md`.

**Set up, by tool:**

- **Claude Code:** save each chosen skill as `.claude/skills/<skill-name>/SKILL.md` in their project, or in `~/.claude/skills/` if they want it in every project.
- **Codex:** save each chosen skill as `.agents/skills/<skill-name>/SKILL.md` in their project, or in `~/.agents/skills/` for every project.
- **claude.ai or the Claude desktop app:** each skill needs to be uploaded as a zip of its folder. If you can create downloadable files, make a zip for each chosen skill containing `<skill-name>/SKILL.md`. Otherwise point them to the skill folders at `https://github.com/nxh584/ai-pm-toolkit/tree/main/skills`. Then guide them: open **Customize**, then **Skills**, choose to upload a skill, and upload each zip. Mention that skills need code execution turned on in Claude's settings, and that skills added here also load in Claude Code if they use it later.
- **ChatGPT:** if their plan offers skills, guide them to upload the same zips. If not, skip this and offer the prompt cards (Component E) instead.

**Check:** ask them to start a new conversation and type: "I have a vague idea for a feature and want to sharpen the problem before doing anything else." The AI should start asking about the problem, one question at a time, rather than jumping to a solution.

---

### Component C: Project instructions for agent apps

**Offer to:** Claude Code and Codex users.

**Explain:** "This is a short file in your project folder that sets how the AI works with you by default: understand the problem first, keep things simple, and be clear about what it's assuming."

**Set up:** fetch `{RAW}agent-setup/AGENTS.md` and `{RAW}agent-setup/CLAUDE.md`.

- Save `AGENTS.md` in their project folder. Codex reads it.
- Save `CLAUDE.md` alongside it. It contains one line, `@AGENTS.md`, which tells Claude Code to read the same instructions.
- If either file already exists, add the toolkit's content to the end of it instead of replacing it, and show them what you added.

**Check:** "Your project instructions are in place. From your next session, the AI will work as a product thinking partner by default."

---

### Component D: A project in claude.ai or ChatGPT

**Offer to:** people who mainly use Claude or ChatGPT in the browser or desktop app.

**Explain:** "A project is a workspace where your context doc and working preferences are loaded into every conversation automatically, so you don't have to start from scratch each time."

**Set up:** this is done in the app, so guide them through it:

1. In Claude, open **Projects** and create a new project. In ChatGPT, create a new project from the sidebar.
2. Name it after their product, or something like "PM workspace".
3. Paste this into the project's instructions:

```
I'm a product manager. Help me think clearly about user problems and make good product decisions.

When a request is ambiguous in a way that would change your answer, ask me about it first. Otherwise, say what you're assuming and go ahead; I'd rather react to a draft than answer questions I've already answered.

When I'm working on a problem, help me separate the problem from the solution. If I describe a feature, ask what need sits behind it.

When you produce something substantial, such as a PRD, a recommendation or a prototype, tell me whether you think it solves the actual problem and what you're least sure about. Suggest edge cases and risks, labelled as your suggestions.

When I share user research, stay close to what users actually said and keep their words.

Write like a sharp colleague: clear, direct and without jargon unless I use it first.
```

4. Add their `my-context.md` to the project's files or knowledge.
5. Save the project.

**Check:** ask them to open a new conversation in the project and type: "I have a product problem I want to work through." The AI should refer to their product and ask a focused question rather than give generic advice.

---

### Component E: Prompt cards

**Offer to:** everyone. Make it the main offer for ChatGPT users without skills, and a lightweight extra for everyone else.

**Explain:** "Prompt cards are ready-made prompts for specific PM moments. You paste one into any AI chat and it runs a short guided conversation."

The cards are:

1. **Problem statement:** sharpen a vague problem
2. **User research synthesis:** turn raw notes into patterns and insights
3. **PRD draft:** draft a lightweight PRD through conversation
4. **Prioritisation pressure test:** test a prioritisation call before committing
5. **Stakeholder prep:** prepare for a stakeholder conversation
6. **Ship or kill:** decide whether to ship, iterate or stop
7. **Competitor analysis:** analyse competitors for product implications
8. **Weekly reflection:** a short weekly review of what moved and what didn't

Ask which are most relevant to their work, and give a link to each one they choose: `https://github.com/nxh584/ai-pm-toolkit/blob/main/toolkit/no-code/prompt-cards/<card-name>.md`. The file names are `problem-statement`, `user-research-synthesis`, `prd-draft`, `prioritisation-pressure-test`, `stakeholder-prep`, `ship-or-kill`, `competitor-analysis` and `weekly-reflection`.

**Check:** "You have [n] prompt cards ready. The one that best fits what you told me is [card], here: [link]."

---

### Project management resources

If they manage project delivery, offer the starter pack at https://github.com/nxh584/ai-pm-toolkit/tree/main/project-management. Recommend the status update, risk and dependency review, meeting follow-up or delivery planning resource based on their goals. Offer the delivery context template and record their chosen resource links in MY-TOOLKIT.md.

### Component F: MCP server

**Offer to:** Claude Code, Codex, Claude desktop app or ChatGPT desktop app users who are comfortable running commands in a terminal. Skip it for everyone else, and say they get most of the same benefit from skills.

**Explain:** "The MCP server connects your AI tool directly to the whole toolkit, so it can look up the right prompt or skill and read your context doc for you."

**Set up:**

1. Check Python 3.10 or later is available with `python3 --version`.
2. Get the toolkit, for example with `git clone https://github.com/nxh584/ai-pm-toolkit`.
3. Run `cd ai-pm-toolkit/mcp-server && ./scripts/setup.sh`. It installs the server and prints the exact commands for their tools.
4. Connect it:
   - Claude Code: `claude mcp add --scope user ai-pm-toolkit -- ai-pm-toolkit-mcp`
   - Codex and the ChatGPT desktop app: `codex mcp add ai-pm-toolkit -- ai-pm-toolkit-mcp`
   - Claude desktop app: add the server to `claude_desktop_config.json` (Settings, then Developer, then Edit Config), as shown in `mcp-server/README.md`, and restart the app.

If the command is not found, use the full path that the setup script printed.

**Check:** "Ask me to list what the AI PM Toolkit offers. I should call the `list_toolkit` tool and show you the skills and prompts."

---

## Phase 3: Create MY-TOOLKIT.md

When the chosen parts have been set up and checked, create a personalised `MY-TOOLKIT.md` from the template at `{RAW}MY-TOOLKIT.md`. Replace every bracketed placeholder with real details from this conversation, and remove any line that does not apply to them.

Save it in their project folder if you can write files. Otherwise give it to them as a download or a copyable block, and suggest they add it to their Claude or ChatGPT project if they made one.

---

## Closing

Finish with:

> You're set up. Here's what's in place: [short list].
>
> Next time, start a conversation with "Read MY-TOOLKIT.md" (or open your project) and tell me what you're working on.
>
> The one thing to do now: [a concrete first action based on their answer to question 5].

Make the first action specific. For example: "Open a new conversation in your project, paste in that prioritisation list you mentioned, and ask me to pressure-test it."
