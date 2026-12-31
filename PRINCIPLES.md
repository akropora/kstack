# kstack principles

One page. The philosophy, not the mechanics. Steal this into any repo's
`CLAUDE.md`; the skills and tools enforce it.

Four focuses, in priority order when they collide: **security > scalability >
efficiency > simplicity.** A thing that leaks is wrong however clean it reads; a
clever one-off that can't move to the next repo is next-wrong. Simplicity is the
tie-breaker, not a license to ship something that leaks or won't travel.

## Simplicity (the ladder)

Stop at the first rung that holds: does it need to exist (YAGNI) → already in
the repo → stdlib → native platform feature → installed dep → one line → the
minimum code that works. Read the whole problem first, *then* climb. Deletion
over addition. Boring over clever. (This is ponytail; kstack just makes it the
house default.)

## Efficiency (productivity-per-token)

Tokens are the budget. Every habit here exists to spend fewer of them per unit
of shipped, verified work:

- **Orient cheaply.** A map before a read (the `repo-map` skill). Never read a
  file to learn what it is.
- **Skill-first.** A scoped task loads one skill that names the exact files —
  never a repo sweep.
- **Say less.** Lead with the result. Explanation longer than the code is debt.
- **Agree on the cheap version first.** A frame before a render, a direction
  before a site, a plan before a migration. Rework is the largest token cost.
- **Measure it.** PPT is a number (`kstack/bench`), not a vibe. A change that
  claims to save tokens proves it.

## Security

- No secrets in the repo; rotate with a tool, never by hand; never print a key.
- Trust boundaries keep their validation even when the diff gets lazy.
- Destructive commands pass a guard before they run (`kstack/guards`).
- Verify a second access path before touching sshd / firewall / policy.

## Scalability

Portable beats clever. A skill, guard or check that only works in one repo is a
script; one that drops into any repo is the product. Ship the method and
leave your own look, names and paths at home. Idempotent
always — every step safe to re-run.

## The non-negotiable: evidence

Lazy code without its check is unfinished. Non-trivial logic leaves one runnable
check behind — the smallest thing that fails if the logic breaks. A change
reports its verification output; a PR carries its own proof. "It works" without
the command that shows it is not done. For anything visual, the evidence is a
picture, and somebody has looked at it.
