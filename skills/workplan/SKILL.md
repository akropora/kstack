---
name: workplan
description: Writes a phased work plan with a real check for each phase, then executes it step by step across sessions. Use to plan, scope or sequence work that will not fit one session - a build, migration, upgrade or launch - or to "resume the plan" or "do the next phase" when docs/plan.md exists. NOT for a task one session can finish (just do it), and NOT for handing work to a small local model (use term-plan).
---

# workplan

A plan is `docs/plan.md`: phases, steps, checks and progress in one file, so a fresh session can
pick it up cold. If it exists with unfinished steps, the request is probably **Execute**.
(An older plan may keep its progress in `docs/progress.md`; go on using that file.)

## Write

1. **Goal and limit.** Know what is true when this is finished, and the hard limit: a deadline,
   a budget, a machine that must stay up. Ask one round of questions if the repo and the request
   do not answer it. Then go on, with assumptions written down.
2. **Measure.** Look at the code, the running services and the open issues the plan depends on.
   Every fact about a system gets its source: `from: <command>` or `from: user, <date>`. A fact
   you could not check becomes a step in phase 1. Read-only subagents help when several large
   areas are independent; otherwise look yourself.
3. **Settle what is shared before you write steps:** the phase order, one name for each concept,
   and the exact path of any file that more than one phase touches.
4. **Write it** from `${CLAUDE_SKILL_DIR}/templates/plan.md`. Put the riskiest unknown first, and
   make each phase leave the project working.
   - A step is one action with its result. Give exact commands and paths where a mistake is
     costly. Elsewhere state the outcome and leave the method open.
   - Mark **ASK FIRST** on any step that deletes data, spends money, publishes, changes access,
     or cannot be undone with one command.
   - Point to the command that gives a number instead of copying the number, and use a glob
     instead of a list. Copies go stale.
5. **Try to break it.** Reread it as a stranger who will follow it literally. Run each check
   command that is safe to run now: it should fail, because the work is not done. For a plan that
   is long or risky, offer the user a review by a subagent that has not seen this conversation.
6. **Commit it** and report the phases, the ASK FIRST steps and your assumptions. Suggest a
   fresh session for phase 1.

## What counts as a check

It names a command, the output that means pass, and something in the world to compare with: a
file, a process, a response. **It must be able to fail.** "Confirm it works" is not a check.
Neither is comparing two documents, or taking the expected value from the thing under test.

## Execute

1. Read `CLAUDE.md` and the plan. Grep large logs; do not read them whole. Start at the first
   open step.
2. Run the checks of the phases already passed. If one fails, fix that first.
3. Do the step, run its check, tick it, and write the real output under it with the date. Commit
   the change and the tick together. Never record a step as done without its output.
4. At an **ASK FIRST** step, stop. Say what it changes and what it costs if it is wrong.
5. If a step turns out wrong, correct the plan in the same commit with the reason, then do the
   right thing. Do not follow a step you know is wrong.
6. When you fix a bug, ask what would make the next one like it impossible, and build that if it
   is small. A comment does not stop anyone.
7. At the end of a phase, run its check and report the output. Continue while the user wants you
   to and nothing needs asking.

When the last phase passes, tell the user which check caught something real and which passed
while something was broken. Then delete the plan or mark it finished, as they prefer.

## Verify

    grep -c '^Check:' docs/plan.md      # one for each phase
    grep -n '<[a-z]' docs/plan.md       # no template blanks left
