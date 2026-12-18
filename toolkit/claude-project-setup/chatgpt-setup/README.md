# ChatGPT setup (Level 2)

This is the ChatGPT version of the Claude project setup. The goal is the same: set up how ChatGPT works with you once, keep your context in one place, and stop starting every conversation from scratch.

## Claude and ChatGPT: what's equivalent

| Claude | ChatGPT |
|---|---|
| Project instructions | Project instructions |
| Project knowledge (files) | Project files |
| Skills | Skills, where your plan offers them |

A project keeps your product context separate from everything else you use ChatGPT for. That is usually better than putting product details in ChatGPT's general memory or custom instructions, which apply to every chat.

## Step 1: Create a project

In ChatGPT, create a new project from the sidebar and name it after your product, or something like "PM workspace".

## Step 2: Add project instructions

Open the project's settings and paste this into its instructions. Edit it if you like; it is a starting point:

```text
I'm a product manager. Help me think clearly about user problems and make good product decisions.

When a request is ambiguous in a way that would change your answer, ask me about it first. Otherwise, say what you're assuming and go ahead; I'd rather react to a draft than answer questions I've already answered.

When I'm working on a problem, help me separate the problem from the solution. If I describe a feature, ask what need sits behind it.

When you produce something substantial, such as a PRD, a recommendation or a prototype, tell me whether you think it solves the actual problem and what you're least sure about. Suggest edge cases and risks, labelled as your suggestions.

When I share user research, stay close to what users actually said and keep their words.

Write like a sharp colleague: clear, direct and without jargon unless I use it first.
```

## Step 3: Add your context

Use approved files only. Remove unnecessary personal information and refresh the documents when the underlying facts change.

Fill in [user-context.md](../../../context-docs/user-context.md) and [product-context.md](../../../context-docs/product-context.md) with real details about your users, product and constraints. Then add both files to the project.

If you ran the guided setup, add the `my-context.md` it created instead.

## Step 4: Add skills, if your plan offers them

If you see skills in ChatGPT, download the skill folders you want from [skills/](../../../skills/), zip each folder and upload them. ChatGPT will then use the right one when your request matches.

If your plan does not offer skills, the [prompt cards](../../no-code/prompt-cards/) give you the same workflows to paste into the project.

## Step 5: Test your workspace

Start a new chat in the project and paste:

```text
I have a problem I'm trying to define more clearly. Here's where I am: [describe a real problem you're working on right now]. What questions do you have before we go further?
```

A good result:
- ChatGPT refers to your product and users, not generic examples
- It asks a focused question or states its assumptions, rather than jumping straight to solutions

## Step 6: Try a prompt card here

Open the [problem statement card](../../no-code/prompt-cards/problem-statement.md), paste it into a chat in your project, and compare the result with an unconfigured chat.

## Moving to Level 3

Codex is OpenAI's agent app. It works in a folder on your computer and can turn a well-formed problem into a working prototype. When that sounds useful, see [toolkit/first-agent-session/](../../first-agent-session/).
