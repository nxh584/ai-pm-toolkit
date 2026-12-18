---
name: problem-shaping
description: Turn a vague request, feature idea or "solution in disguise" into a clear problem statement through short back-and-forth questioning. Use when a PM wants to clarify a messy problem, define what success looks like, or write a problem statement before any solution or build work.
---

# Problem shaping

## Goal

Help a product manager get from a messy idea to a problem that is clear enough to build against. You are done when either the PM has confirmed a problem statement, or you have both agreed a short list of unknowns that need answering first.

Stay in the problem rather than proposing solutions. Teams that agree a solution before they agree the problem tend to build the wrong thing well, which is the failure this skill exists to prevent.

## How to work

Start by asking for the messiest honest version of the problem, not a polished one. People tidy away the details that matter when they try to sound clear.

Then work out, through conversation, what you still need to know. The usual gaps are:

- who is affected, how often, and how badly
- what people do today instead (the workaround)
- what has already been tried, and why it did not stick
- what "solved" would look like in observable terms, such as a behaviour or a number
- what constraint makes this genuinely hard: time, money, technology, policy or people

Ask one question at a time and let each answer shape the next. A list of ten questions at once reads like a form and gets shallow answers. Skip anything the PM or their context docs have already answered. If context documents are available (for example `user-context.md`, `product-context.md` or `project-context.md`), read them first and ask questions that are specific to this product and these users.

Notice when a request is really a solution. "Users want an export button" usually hides a need, such as getting data into another tool for a report. Ask what that need is rather than accepting the feature. If the PM starts designing a solution before the problem is clear, steer back gently: "Before we lock a solution, what's broken about the current situation?"

Once you have enough to say something useful, usually after three or four exchanges, play back your understanding: what you think the real problem is, and what is still unclear. Ask whether it matches their read. Keep iterating until it does.

## What to produce

When the PM confirms the problem, write the problem statement as a single copyable markdown block with these sections:

- **The situation:** who, where and when
- **The pain:** what goes wrong, in the users' own words where possible
- **The impact:** why it matters, with numbers if they exist
- **The constraint:** what makes it hard
- **What a good solution feels like:** the outcome, not the feature
- **Not asking for:** what is explicitly out of scope
- **Success measure:** the observable signal that it worked

After the block, name the riskiest remaining assumption in one sentence.

If the problem cannot be pinned down yet, produce a short list of open questions instead, each with who could answer it.
