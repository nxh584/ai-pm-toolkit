# Claude Project setup guide

This guide is written for first-time setup. Follow the steps in order.

## Step 1: Create a new Claude Project

In Claude, open the sidebar and select **Projects**. Click **New Project**, then name it **AI PM Workspace**.

If you do not see Projects right away, look in the main navigation area first and then in any overflow menu.

## Step 2: Set your Project Instructions

This is where you tell Claude how to behave in every conversation in this project.

Open your new project, find the **Project Instructions** field, and paste this text. Edit it if you like; it is a starting point:

```text
I'm a product manager. Help me think clearly about user problems and make good product decisions.

When a request is ambiguous in a way that would change your answer, ask me about it first. Otherwise, say what you're assuming and go ahead; I'd rather react to a draft than answer questions I've already answered.

When I'm working on a problem, help me separate the problem from the solution. If I describe a feature, ask what need sits behind it.

When you produce something substantial, such as a PRD, a recommendation or a prototype, tell me whether you think it solves the actual problem and what you're least sure about. Suggest edge cases and risks, labelled as your suggestions.

When I share user research, stay close to what users actually said and keep their words.

Write like a sharp colleague: clear, direct and without jargon unless I use it first.
```

## Step 3: Add your context docs as Project Knowledge

Project Knowledge is a set of files Claude reads at the start of every conversation in this project.

Do this in order:

1. Open [/context-docs/user-context.md](../../context-docs/user-context.md) from this toolkit.
2. Fill it in for your product using plain language:
   - Who They Are (Specifics): who your users actually are in real terms
   - What They're Trying to Accomplish (Direct Quotes): what users say they are trying to get done
   - What Makes Them Give Up: where they get stuck or abandon the flow
   - What Makes Them Pay Attention: what triggers action or return usage
   - Evidence (Interviews / Support / Sales): raw quotes and real examples
   - Their Mental Model: how users think the product should work
   - Success for Them: what a good outcome looks like from the user's view
3. Save the file and upload it to Project Knowledge.
4. Repeat the same process for [/context-docs/product-context.md](../../context-docs/product-context.md):
   - What the Product Does and Who It's For: one clear paragraph about value and audience
   - Institutional Memory: what you already tried and why it did not work
   - Hard Constraints: non-negotiable limits (team, legal, technical, timeline)
   - Soft Constraints: strong preferences and team norms
   - What "Quality" Means Here: how your team defines good output
   - Current Known Unsolved Problems: important open issues you still need to solve

The project makes this context available in related conversations. Check that Claude has used the relevant information and update files as the product changes. Use approved material only.

## Step 4: Test your workspace

Start your first conversation in this project and paste this prompt:

```text
I have a problem I'm trying to define more clearly. Here's where I am: [describe a real problem you're working on right now]. What questions do you have before we go further?
```

What to look for:
- Claude refers to your product and users, not generic examples
- Claude asks a focused question or states its assumptions, rather than jumping straight to solutions

If both happen, your workspace is configured correctly.

## Step 5: Add the toolkit's skills

Skills teach Claude how to handle common PM moments, such as shaping a vague problem or reviewing a prototype honestly. Once added, Claude uses the right one when your request matches, in this project and every other conversation.

1. Download the skill folders you want from [skills/](../../skills/) and zip each folder.
2. In Claude, open **Customize**, then **Skills**, and upload each zip.
3. Make sure each skill is turned on.

Skills need code execution to be turned on in Claude's settings. The [skills README](../../skills/README.md) has more detail.

To check it worked, start a new conversation in the project and type: "I have a vague idea for a feature and want to sharpen the problem first." Claude should start asking about the problem rather than suggesting features.

## Step 6: Try a prompt card here

The Level 1 prompt cards work better now that your project has context loaded. Open the [problem statement card](../no-code/prompt-cards/problem-statement.md), paste it into this project, and compare the result with a generic chat.
