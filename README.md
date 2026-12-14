# kstack

Skills, standards, a guard, and a measurement harness that make a coding agent
spend **fewer tokens per unit of shipped, verified work** — productivity-per-token
(PPT).

kstack doesn't invent a framework. It extracts the handful of habits that
actually move the number and makes PPT something you can *measure*, not just
claim. No role-play, no agents-for-agents, no speculative layers.

## The number

`kstack/bench` measures what a task forces into context the kstack way (a skill
or map that names exactly what to read) versus baseline exploration. On the repo
it was built in:

```
task                   baseline    kstack     saved   ratio
orient (whole repo)   6,779,161     6,794  6,772,367  997.8x
add a site page         113,575    11,202   102,373   10.1x
rotate a gateway key     18,899       396    18,503   47.7x
--------------------------------------------------------
median ratio: 47.7x   context cut: 99.7%   (tokens ~= chars/4)
```

It's a context-size proxy, not billed tokens — context is the dominant cost, so
the **ratio** is the honest metric. Run it on your own repo; the task list is
repo-specific and meant to be edited.

## What's in it

| Piece | What it does |
|-------|--------------|
| `PRINCIPLES.md` | One page: security > scalability > efficiency > simplicity, the simplicity ladder, PPT-as-a-number, the evidence rule. Paste into your `CLAUDE.md`. |
| `skills/skill-author/` | The skill-authoring standard + a 10-point checklist. Write skills that fire right and name exactly what to read, so one skill is read instead of a dozen files. |
| `bench` | The PPT harness above. Deterministic, no model runs, CI-able. |
| `guards/guard-bash.py` | A `PreToolUse` Bash hook that blocks only the unrecoverable (`rm -rf` of a root, `mkfs`, `dd` to a raw device, fork bomb, `iptables -F`, force-push to main) plus your own named footguns. Anchored to command position, so it won't trip on a command that merely *mentions* one. Bypass: `# kstack:allow` or `KSTACK_GUARD_OFF=1`. |
| `shrink` | Opt-in wrapper that compresses noisy command output (collapses repeats, drops progress chatter, caps head+tail). The portable 80/20 of RTK's idea. |
| `init` | Drops the portable pieces into any repo and merge-installs the hook. Idempotent. |

## Install

```sh
git clone https://github.com/akropora/kstack
kstack/init /path/to/your/repo
```

Copies `PRINCIPLES.md`, the guard, `shrink` and the `skill-author` standard into
`<repo>/kstack/`, and adds the guard hook to `<repo>/.claude/settings.json`
without disturbing what's there. Then paste `PRINCIPLES.md` into your
`CLAUDE.md`. Re-run any time; it adds the hook only once.

`./bench` runs out of the box against this repo; edit its task list to measure
your own (see the comment in `bench`).

## Honest ceilings

- Token counts are `chars/4` — a ratio-stable heuristic, not a tokenizer.
- The bench's baseline file lists are hand-estimated "what you'd read by
  exploration"; the ratio is defensible, the absolute is approximate.
- The guard blocks catastrophe, not mistakes; it is a seatbelt, not a linter.
- `shrink`'s head+tail cap can hide the middle of very long output (it will tell
  you how many lines it dropped). For deep per-command filtering, use
  [RTK](https://www.rtk-ai.app/).

## License

Apache-2.0. See `LICENSE`.
