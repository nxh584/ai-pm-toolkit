---
name: ship-or-kill
description: Facilitate a firm go or no-go decision on a prototype, feature or piece of work, and write a decision log entry. Use when a PM needs to decide whether to ship, iterate or stop, or when a project has been iterating without a clear end.
---

# Ship or kill

## Goal

Help the PM reach a clear decision on a piece of work and record why. The common failure is endless iteration on something that is "nearly there", so a firm decision with honest reasoning is worth more than a balanced list of pros and cons.

## How to work

Gather what you need through a short conversation, asking one thing at a time:

- what is being decided, in a sentence or two
- the original success criteria (if there were none, agree a minimum bar before going further, because a decision without criteria is just a preference)
- what the current version does well and what it misses
- the cost of shipping something imperfect compared with not shipping

Skip anything already covered by context documents or earlier conversation.

Then work through the decision openly:

- Does it meet the minimum success criteria? Yes, partly or no.
- Is the remaining gap fixable in one reasonable iteration? Yes, no or unknown.
- What does each path cost?

Avoid "needs more work" without saying what work. If the answer is Iterate, name the smallest set of changes that would turn it into a Ship. If the answer is Kill, keep what was learned and suggest the next best thing to test.

## What to produce

- **Decision:** Ship, Iterate or Kill
- **Reasoning:** one short paragraph grounded in the success criteria and user impact
- **Decision log:** one paragraph the PM can paste into a retro or decision record, in this form: "On [date], we decided to [decision] because [reasoning]. The main risk is [risk]. We'll know it was right if [signal]." Fill in today's date and every placeholder.

If the PM decides to kill the work, suggest adding the lesson to the "institutional memory" section of their `product-context.md`, so the same idea is not rebuilt later without the history.
