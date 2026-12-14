---
name: skill-author
description: Write a new skill, or review an existing one, to the kstack house standard. Use when adding a SKILL.md, auditing one that misfires or sprawls, or deciding whether a task even deserves a skill. NOT for writing the code a skill points at (that's the skill's own domain) and NOT for prose docs (a skill is an instruction sheet, not an explainer).
---

# skill-author

A skill is a one-screen instruction sheet that fires at the right moment and
names the exact files, so the agent skips a repo sweep. It is not documentation
and not a tutorial. The win is tokens: a good skill is read instead of a dozen
files. The worked examples in `skills/examples/*` pass this standard — match them.

## First rung: does it deserve a skill?

Skip the skill if a one-line note in the file it would describe, or the task
being a plain reuse of an existing skill, already covers it (PRINCIPLES.md
ladder). A skill earns its place only when a task **recurs**, **spans files a
sweep wouldn't connect**, or **has a footgun** worth naming up front. One
implementation ≠ a skill.

## The shape (copy it)

    ---
    name: <kebab, == folder name>
    description: <trigger, see below>
    ---

    # <name>
    <ONE orienting line: the mental model. "A device is a folder." "One tool does all of it.">

    ## <Read first / what to read>
    Name the few files this touches. "Read only what this names — not the repo."
    Cross-ref the device CLAUDE.md or sibling skill that owns deeper rules.

    ## <Steps / Commands>
    Imperative. Exact paths, real line refs, runnable command blocks. Bold the
    load-bearing warning (never hand-edit the live box; the dead-man switch).

    ## <Gotchas / Don't>     (only if there's a real footgun)

    ## Verify
    One concrete check. "Report its output." "Commit by path."

Target ~30 lines, 50 hard ceiling. Longer means it's becoming a doc — cut.
(Exempt: a meta/reference skill that carries a rulebook or checklist — like this
one — may run longer. Task skills do not.)

## The description is the whole game

It is the only thing read at trigger time, so it is a **trigger, not a
summary**. It must carry: what the skill does, *when to reach for it* ("Use
when/for …"), and an explicit **NOT-scope** that routes to the sibling skill
that does cover it ("NOT for X — use Y"). Name the words a user would actually
type. A description that only summarizes the body will misfire.

## The checklist (run this to review any skill)

1. **name** == folder name, kebab-case.
2. **description** is a trigger: has a "Use when/for", an explicit NOT-scope, and
   the user's own words. Not just a restatement of the title.
3. **One orienting line** up top — a mental model, not a feature list.
4. **Names the files**, doesn't make the agent hunt. Says "read only what this names."
5. **Exact paths / commands**, not prose directions. Line refs where they help.
6. **Footguns bolded**, and the "never hand-edit live / check a second path" rule
   where the task touches access, secrets, or deploy.
7. **Deploy at the smallest scope** that works, named explicitly.
8. **Verify section**: a concrete check, "report output", "commit by path".
9. **Cross-refs** siblings with `(→ skill)` instead of duplicating them.
10. **Under ~50 lines**, no role-play, no speculative "you might also".

A skill passes or it gets one concrete fix per failed item — never a vague "tighten it".
An item is **n/a** when the skill has nothing of that kind: a read-only or
tool-driven skill with no deploy, no verifiable change, or no commit (an
orientation map, a key-rotation wrapper) does not fail items 6–9 for lacking them. n/a is not a free pass —
use it only when the action genuinely cannot exist, not when it was skipped.

## Verify

Reviewing: run the 10-point checklist, output a pass or a per-item fix list.
Writing: the new skill passes its own checklist. Commit the SKILL.md by path.
