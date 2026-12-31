---
name: skill-author
description: Writes, reviews and prunes the text an agent loads - skills, CLAUDE.md, memory, system prompts - and sets up a repo's first skills. Use for "write a skill for this", "review my skills", "this skill never fires" or "fires too often", "clean up my instructions", "make my system prompt better" or "cut my token usage". NOT for documentation people read, or one-off prompts.
---

# skill-author

A skill earns its tokens by saying what the agent could not work out cheaply: which files matter,
which command is the right one, what bites. The agent already knows how to code, write and
design. Everything it would have done anyway is cost.

## Does it deserve to exist?

Yes if the task recurs **and** it connects files a search would not, has a trap, or needs a taste
or a process the user has settled. Otherwise put one line in `CLAUDE.md` or in the file concerned.

## Write it

- **The description is the trigger.** It is all the agent sees when it decides. Third person: what
  it does, "Use when/for" with the words a user would type, and "NOT for X (use Y)" for the nearest
  neighbours. Under 1,024 characters, and no angle brackets.
- **Open with the mental model** in a sentence or two. "A device is a folder."
- **Name exact files and commands,** and say what to skip. Bundled files sit in the skill's own
  folder, one level deep, each with a word on when to read or run it. Reach a script through the
  skill-directory variable, as the lint command below does.
- **Match freedom to risk.** Fragile, irreversible or must-be-identical: the exact command, or better,
  a script. Judgment work: the goal, the standard and the reason, with the method left open.
- **Say why, once.** A reason carries over to cases the rule did not foresee. Capitals and "you MUST"
  do not. Keep bold for the one or two things that do damage.
- **Say when to stop and ask,** and for what. Otherwise let it work.
- **End with a check that can fail,** and have its output reported.
- About 30 lines for a task skill, 100 for a method. Past that, move detail into a reference file.

## Review one

1. Run `${CLAUDE_SKILL_DIR}/lint <skills dir>` and fix what it reports.
2. Read it as an agent with no other context. For each line ask: would the agent do this anyway? Is it
   still true? Check every path and command against the repo.
3. Look for rules that cancel each other, and for a sibling skill that claims the same request.
4. **Try it.** In a fresh session give three requests: one that should fire it, one phrased
   differently, and one near miss that should not. Run the first without the skill as well; if the
   result is as good, delete the skill.

Give one concrete fix for each problem, never "tighten it".

## Bring old skills up to a newer model

Skills written for an older model carry its crutches. Cut the step-by-step for things the model now
does well, personas, repeated warnings, "think carefully", forced subagents and rigid line or word
quotas. Keep the facts, traps, taste and checks: those came from the project, not from the model.
Then try it again as above. Shorter is the usual result, not the goal.

## Clean up everything an agent loads

For "clean up my instructions" or "cut my token usage". Work from the most-loaded text to the least.

1. **Measure first.** List each source with its size and how often it loads:
   - every turn: system prompt or account preferences, global and project `CLAUDE.md`, the memory
     index, every skill's description, plugin hooks
   - on demand: skill bodies, memory files, documents
2. **Count real use.** Search the session transcripts (`~/.claude/projects/**/*.jsonl`) for each skill's
   calls and the date of the last one. A skill that only names dead things goes, whatever its count.
3. **Find the copies.** One skill can load from the user folder, the project, a plugin and an account
   sync at once. Keep one, where it is maintained.
4. **Find the conflicts.** Two rules that disagree ("do everything", "do the least") cost more than
   either. Settle it in one sentence.
5. **Move, then cut.** A fact needed for one task belongs in that task's skill, not in `CLAUDE.md`.
   Delete what the agent does by default. Keep the user's taste, the traps and the checks.
6. **Delete so it can come back.** Git for tracked files, the Trash for the rest. Ask before
   anything that cannot be undone, such as a published page.
7. **Measure again,** and report every-turn tokens before and after.

## Set up a repo's first skills

1. Map the repo (→ repo-map), read `CLAUDE.md`, the README, the CI config and the scripts. Then
   `git log --since=3.months --name-only --format=` shows which files change together.
2. Propose three to seven skills, with the evidence for each, and ask which to write. Common shapes:

   | Shape | Carries |
   |-------|---------|
   | Edit a page or screen | the file, its siblings, the preview, the smallest deploy |
   | Add or change a service | its contract, the restart that really reloads it, the health check |
   | Ship a feature end to end | a finished one to copy, and every place that must be registered |
   | Handle keys or access | the one tool that does it, and what is never printed or hand-edited |
   | Change the config of a thing | the manifest, what reads it, the audit |
   | Daily status | one read-only command, and how to read its output |
   | Release or migrate | the order, the point of no return, the rollback |

3. Write them into `.claude/skills/<name>/SKILL.md` with this repo's real paths. A generic skill is
   worth little.

## Verify

`lint` passes, and you report what the three trial requests did. Commit by path.
