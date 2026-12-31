---
name: term-plan
description: Turns one task into a short, fully decided plan that a small local model (Ollama, llama.cpp, MLX) can execute in a separate agent session, with the code already written and a script that proves the result. Use when the user wants to hand work to a local or cheap model, or asks for a PLAN.md for one. NOT for work a frontier model will do (use workplan).
---

# term-plan

You decide and write; the small model types. It never sees this conversation, and it cannot be
trusted to judge, debug or report. So every decision is made here, every line of code is staged
here, and a script gives the verdict.

## How small models fail

Seen repeatedly with a 9B model driving a coding agent. Design each failure out:
- It reports output that never happened, and success after a failed edit. Never rely on its word.
- It invents paths. Give absolute ones that you have checked.
- It writes code that does not run. Stage finished, tested code.
- It guesses instead of reading, repeats checks, and hangs after starting a subagent.
- Long output fills its window, and it then forgets the first steps.

It is dependable at running a named command, copying a file, applying a patch and running a test.

## Procedure

1. **Know the executor.** Which model, how it is launched, its context size, tokens per second. Ask
   if the repo or memory does not say. Assume about 8 tool calls and 40 lines of output a call
   unless it has been measured higher.
2. **Read** the files the task touches and `git status`. If there is uncommitted work, ask whether to
   commit it first: the proof and the rollback both need a clean tree.
3. **Ask now** whatever would change the plan. The executor cannot ask later. If part of the task
   needs judgment, do that part yourself and plan only the mechanical rest.
4. **Stage the work** in `.term-plan/`, smallest step first:
   - A change: make it, test it, `git diff --binary > .term-plan/1.patch`, then undo **only the files
     you changed**. The step is `git apply`.
   - A new file: write it to `.term-plan/files/` and test it. The step is `cp`.
   - A generated or bulk change: one exact command, tried on a copy.
5. **Write `.term-plan/verify.sh`** (below), with at least one check of behaviour and one of scope.
6. **Prove the plan.** In a scratch worktree (`git worktree add <tmp> HEAD`), run every step and then
   verify: it must end in `PLAN_OK`. In the real tree, before the work, it must end in
   `PLAN_FAILED`. Remove the worktree. Without git, do the same on a copy of the folder.
7. **Write `PLAN.md`** (below), under 60 lines. Add it and `.term-plan/` to `.git/info/exclude`.
8. **Hand over:** the launch command, the number of tool calls, and a time estimate if you know the
   model's speed. More than 8 calls? Split it into `PLAN-1.md`, `PLAN-2.md`, each with its own verify.
9. **When the user comes back,** run `verify.sh` and `git diff --stat` yourself. Report that, not what
   the executor said.

## verify.sh

```sh
#!/bin/sh
# One line per check, then PLAN_OK or PLAN_FAILED.
cd "${1:-/ABSOLUTE/REPO}" || { echo PLAN_FAILED; exit 1; }
fail=0
check() {  # label, expected last line, command
  got=$(sh -c "$3" 2>&1 | tail -n 1)
  if [ "$got" = "$2" ]; then echo "ok $1"; else echo "FAIL $1: got '$got'"; fail=1; fi
}
check behaviour 'OK' 'python3 -m unittest'
check scope 'src/a.py' 'git status --porcelain | cut -c4-'
[ "$fail" -eq 0 ] && echo PLAN_OK || { echo PLAN_FAILED; exit 1; }
```

The argument lets step 6 point it at the scratch worktree.

## PLAN.md

Keep the rules word for word; they are the guardrail. No conditions, no "...", one action a step,
and each step starts with its tool. Leave out reasons: the model rereads every line on every turn.

```
# PLAN: <title>

## Rules
- Do the steps in order. Run each step one time. Do not add steps.
- Run each command exactly as written.
- Do not start any agent or subagent.
- If an output contains FAIL, stop. Do not fix it. Wait for the human.

## Steps
1. Bash: `cd /abs/repo && git apply .term-plan/1.patch && echo STEP_1_OK || echo STEP_1_FAIL`
2. Bash: `cd /abs/repo && cp .term-plan/files/x.py src/x.py && echo STEP_2_OK || echo STEP_2_FAIL`
3. Bash: `sh /abs/repo/.term-plan/verify.sh`
4. Reply with the last line from step 3. Write nothing else.
```

If a human must look partway, write: "STOP. Do nothing further. The human will check <x>."
A line such as "tell me when it is done" makes a small model start work to confirm it.

## Verify

Report both runs from step 6: `PLAN_OK` in the scratch copy, `PLAN_FAILED` in the real tree.
