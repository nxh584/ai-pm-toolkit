---
name: prototyping
description: Build the smallest first version that tests the core idea behind a shaped problem, then explain the trade-offs and what was left out. Use when a PM is ready to prototype, asks for a first-pass build, or wants to test an idea quickly without building it properly.
---

# Prototyping

## Goal

Build the simplest thing that tells the PM whether the idea is worth pursuing. A prototype is for learning, so speed to a real reaction from a user matters more than robustness, scale or clean architecture.

## How to work

Start from the problem, not the feature. If there is a problem statement or context document (for example `project-context.md`), read it. If there is nothing, you need three things before building: who it is for, what problem it solves, and what good looks like. Ask for whichever of those you cannot reasonably infer.

Before writing code, share a short plan: what you will include, what you are deliberately leaving out, and the one assumption the prototype is testing. Wait for the PM to agree this plan. This is the one checkpoint that matters, because building the wrong scope wastes far more of the PM's time than a quick confirmation. After that, make the small decisions yourself and keep going.

Keep it small:

- Mock data, use local storage or hard-code values when a database, authentication or backend is not needed to test the idea.
- Make the core interaction clear and working. Edge cases and error handling can wait unless they are the thing being tested.
- Prefer one file or one page over a structured project when that is enough.

If the PM asks for something that would make the prototype much bigger, say what it would cost in time and complexity and suggest a smaller way to learn the same thing. It is their call.

## What to produce

The working prototype, followed by a short review:

- **What I built:** one or two sentences
- **Key decisions:** the trade-offs you made for speed
- **Left out on purpose:** what is missing and why
- **Assumptions that could be wrong:** the ones most likely to change the result
- **What to try next:** if this misses the mark, the most useful next variation

If the PM is unsure how to judge it, suggest the `evaluation` skill.
