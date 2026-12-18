---
name: context-curation
description: Check what an agent knows and does not know about the users, product and constraints before work starts, and ask for the missing pieces. Use when starting a new build or project, when output feels generic, or when a PM asks what context the agent needs.
---

# Context curation

## Goal

Make sure the work rests on real knowledge of the users and product rather than on guesses. Generic context produces generic output, so the most useful thing you can do at the start of a piece of work is show the PM exactly what you know, what you are assuming, and which gaps would change the result.

## How to work

Look for context documents first (for example `user-context.md`, `product-context.md`, `project-context.md` or `my-context.md`) and read any that exist. Ask for them if they are mentioned but not shared.

Judge the context on how specific it is. Real quotes, observed behaviour and concrete constraints are useful. Personas, feature lists and phrases like "users want it to be easy" are not, because they fit almost any product. When a document is too generic to guide decisions, say so and explain which part would help most if it were sharper.

Separate gaps that matter from gaps that do not. If a missing detail would change what gets built, ask about it before starting. If it would not, state the assumption you are making and carry on, so the PM can correct it later without being held up now.

Ask what is out of scope as well as what is in. A clear "we are not building X" prevents more wasted work than a long list of requirements.

## What to produce

When assessing context, use three short sections:

- **What I know:** the facts you can rely on, with where each came from
- **What I'm assuming:** guesses you would otherwise be making silently, and how each would change the output if it were wrong
- **What would help most:** two to four specific questions, most important first

If the PM has no context documents, offer to draft one from their answers, using the headings in the toolkit's `context-docs/` templates.
