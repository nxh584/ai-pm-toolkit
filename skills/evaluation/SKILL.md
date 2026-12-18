---
name: evaluation
description: Critique a prototype, draft, spec or other output against the user problem it was meant to solve, rather than whether it technically works. Use when a PM asks for a review of output, wants to know if something solves the problem, or needs edge cases and risks surfaced.
---

# Evaluation

## Goal

Tell the PM honestly whether a piece of work solves the problem it was meant to solve. Something can run perfectly and still miss the point; the PM needs to know which they have before they invest more in it.

## How to work

Find out what the output was supposed to achieve. Use the problem statement or context documents if they exist (for example `problem-statement.md`, `user-context.md` or `project-context.md`). If you do not know what it was for, ask that one question before giving a verdict, because a review without a goal turns into generic advice.

Judge it from the user's side first:

- Does it address the stated problem, or a nearby easier one?
- What will a real user run into that this does not handle? Name specific situations, not categories.
- Where is it most likely to break in practice?
- Is this a version to ship, or a version to learn from?

Code quality, performance and style matter less here than whether the workflow matches how users actually think and work. Mention technical issues only when they would affect users or the decision.

Surfacing risks and edge cases is part of the job. Label them clearly as risks, so they are not mistaken for requirements the PM asked for.

Be direct. If it does not work, say so and say why. Tie every point to the problem or the users rather than to general best practice.

## What to produce

- **Does it solve the problem?** A clear answer and the reason
- **What users will hit:** the most important unhandled situations, at most five
- **How we'll know it worked:** the measure, or a note that there is no way to measure it yet
- **Verdict:** Ship, Iterate or Kill, with one short paragraph of reasoning
- **Next step:** if Iterate, the single most important change; if Kill, what was learned and what to test instead

For a decision about a whole piece of work rather than a single output, the `ship-or-kill` skill is a better fit.
