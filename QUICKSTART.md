# Quickstart

**Prefer a guided setup?** Your AI tool can do this for you. See the [guided setup](./README.md#the-fastest-way-to-get-started) in the README.

---

A focused 30-minute session to get from a problem to a first prototype or draft, with AI doing most of the heavy lifting.

## Before you begin

You need one of these:

- **Claude:** claude.ai or the Claude desktop app (the free plan is fine for this session), or Claude Code
- **OpenAI:** ChatGPT (the free plan is fine for this session), or Codex

You do not need to download this repo. You can copy individual files from GitHub as you go.

---

## Step 1: Set up your AI tool (5 minutes, optional)

**Using claude.ai or ChatGPT?** Skip to Step 2. If you want a workspace that remembers your context between sessions, set up a [project](./toolkit/claude-project-setup/) afterwards.

**Using Claude Code or Codex?** Two quick things make the agent much more useful for PM work:

1. Copy both files from [`agent-setup/`](./agent-setup/) (`AGENTS.md` and `CLAUDE.md`) into the folder you are working in. If the folder already has either file, add the toolkit's content to it rather than replacing it.
2. Install the [skills](./skills/): copy the skill folders into `.claude/skills/` for Claude Code, or `.agents/skills/` for Codex.

> [!TIP]
> Not working in a specific project yet? Create an empty folder such as `my-pm-session/` and use that.

---

## Step 2: Give the AI some context (10 minutes)

This is the most important step. Without context, AI fills the gaps with plausible guesses that are often wrong.

1. Open the user context template, [`context-docs/user-context.md`](./context-docs/user-context.md), and copy it.
2. Fill it in for the main user of whatever you are working on today.

**How to fill it in well:**
- Use real, specific observations. "She checks Slack on her phone before opening her laptop" is useful. "She is a busy professional who values efficiency" is not.
- Include direct quotes where you have them.
- Note what users do not do or do not know. Constraints matter as much as goals.
- Three to five solid observations make a useful start. Use only material approved for your AI environment; preserve source references and distinguish observations from assumptions.

3. Paste it at the start of your conversation, or save it in your project folder if you are using Claude Code or Codex, with:

   > "Here's the context for what I'm working on. Keep it in mind for everything we discuss today."

---

## Step 3: Shape the problem (10 minutes)

Before asking for anything to be built, get precise about the problem. This feels slow the first time. It gets faster, and it saves you an hour of output aimed at the wrong thing.

- **If you installed the skills:** say "Help me shape this problem: [a sentence or two]". The `problem-shaping` skill will take it from there.
- **If not:** paste the [problem statement prompt card](./toolkit/no-code/prompt-cards/problem-statement.md) and describe your problem.

Answer the questions, push back where something feels off, and aim for a problem statement specific enough that someone could act on it without asking you more.

> [!TIP]
> If your problem statement contains more than one core problem, split it. AI works best when the scope is tight.

---

## Step 4: Generate a first pass (5 minutes)

1. Ask for it:

   > "Based on the context and problem statement, give me a first-pass [prototype / spec / brief / plan]. Keep it to the core problem and don't over-build this first version."

   With the skills installed, the `prototyping` skill will share a short plan first. Check it, then let it build.

2. Review what comes out rather than just accepting it:
   - Does it address the actual problem, or a simpler version of it?
   - What is it assuming that you have not confirmed?
   - What is missing?

3. For a structured review, ask "Does this solve the problem we defined?" (the `evaluation` skill handles this), or paste the [review output prompt](./prompts/evaluation/review-output.md).

---

## Step 5: Reflect before you close (5 minutes)

Five minutes now makes your next session noticeably better. Open [`templates/retrospective.md`](./templates/retrospective.md) and answer honestly:

- Where did the AI do well?
- Where did it go wrong, and why? It is usually missing context or a fuzzy problem statement.
- What is one thing you will change about how you set up your next session?

---

## What to expect

- **The first output is a sketch, not a final answer.** Use it to surface assumptions and find what needs sharpening.
- **AI takes you at your word.** A vague problem statement gets a confidently wrong answer rather than a usefully approximate one.
- **Context is the main lever.** Most bad output comes down to something you knew but did not say.

---

## Where to go next

| If you struggled with | Go here |
|---|---|
| Describing the problem clearly | The [`problem-shaping`](./skills/problem-shaping/SKILL.md) skill and [`prompts/problem-shaping/`](./prompts/problem-shaping/) |
| Output that felt disconnected from real users | [`context-docs/`](./context-docs/): make your user context more specific |
| Turning a prototype into a proper spec | [`workflows/discovery-to-spec.md`](./workflows/discovery-to-spec.md) |
| Deciding whether to continue or cut something | The [`ship-or-kill`](./skills/ship-or-kill/SKILL.md) skill and [`workflows/ship-or-kill.md`](./workflows/ship-or-kill.md) |
| Keeping up a regular practice | [`workflows/weekly-pm-routine.md`](./workflows/weekly-pm-routine.md) |

[CHEAT_SHEET.md](./CHEAT_SHEET.md) has everything in the toolkit on one page.
