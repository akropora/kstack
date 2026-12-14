# kstack

**Productivity-per-token (PPT).** Skills, a skill-authoring standard, a
destructive-command guard, and a measurement harness that make a coding agent
spend **fewer tokens per unit of shipped, verified work.**

kstack doesn't invent a framework. It extracts the handful of habits that
actually move the number and makes PPT something you can *measure*, not just
claim. No role-play, no agents-for-agents, no speculative layers.

## The idea in one picture

Every coding task pulls context into the model. The baseline way is to *sweep
the repo* to figure out what matters. The kstack way is to read a skill (or a
map) that **names the exact files** — so the agent reads one page instead of a
hundred. Same verified work, a fraction of the tokens.

```mermaid
flowchart LR
    T(["🛠  coding task"])

    T --> B["baseline<br/>sweep the repo<br/>to find what matters"]
    T --> K["kstack<br/>a skill names<br/>the exact files"]

    B --> BC["≈ 100k tokens<br/>of context"]
    K --> KC["≈ 1k tokens<br/>of context"]

    BC --> W(["✅  shipped,<br/>verified work"])
    KC --> W

    BENCH{{"bench<br/>measures the ratio"}}
    BENCH -.-> BC
    BENCH -.-> KC

    classDef base  fill:#2b1a1a,stroke:#d4756b,color:#f3dede;
    classDef kstk  fill:#15241c,stroke:#5bbd8a,color:#d9f2e6;
    classDef node  fill:#1c2128,stroke:#8b949e,color:#e6edf3;
    classDef meas  fill:#1a2230,stroke:#6ea8fe,color:#dce7ff;
    class B,BC base;
    class K,KC kstk;
    class T,W node;
    class BENCH meas;
```

The ratio is the product. On the repo kstack was built in, the skill-that-names-
the-files path pulled **10–1000× less** context than exploring for the same task.

## The number

`bench` measures what each method forces into context — no model runs, so it's
deterministic, free, and CI-able. On the repo it was built in:

```
task                   baseline    kstack     saved   ratio
orient (whole repo)   6,779,161     6,794  6,772,367  997.8x
add a site page         113,575    11,202   102,373   10.1x
rotate a gateway key     18,899       396    18,503   47.7x
--------------------------------------------------------
median ratio: 47.7x   context cut: 99.7%   (tokens ~= chars/4)
```

It's a context-size proxy, not billed tokens — context is the dominant cost, so
the **ratio** is the honest metric. `./bench` runs out of the box against *this*
repo (smaller, so smaller numbers); the task list is repo-specific and meant to
be edited — point it at your own tasks.

## How it works

Five pieces. One standard for writing the skills, one harness to prove they pay
off, one guard so a cheap agent can't nuke the box, and an installer that drops
the whole set into any repo.

```mermaid
flowchart TD
    subgraph AUTHOR["author once"]
        SA["skill-author<br/>the house standard<br/>+ 10-point checklist"]
        EX["skills/examples<br/>worked skills that<br/>pass the standard"]
        SA --> EX
    end

    subgraph RUN["every session"]
        PR["PRINCIPLES.md<br/>pasted into CLAUDE.md:<br/>the priority order + ladder"]
        GU["guard-bash.py<br/>blocks the unrecoverable<br/>before it runs"]
        SH["shrink<br/>compresses noisy<br/>command output"]
    end

    BE{{"bench<br/>PPT as a number"}}
    IN(["init &lt;repo&gt;<br/>drops it all in,<br/>idempotent"])

    EX -. "proves the shape" .-> BE
    IN --> PR
    IN --> GU
    IN --> SH
    IN --> SA

    classDef a fill:#15241c,stroke:#5bbd8a,color:#d9f2e6;
    classDef r fill:#1c2128,stroke:#8b949e,color:#e6edf3;
    classDef m fill:#1a2230,stroke:#6ea8fe,color:#dce7ff;
    classDef i fill:#241f2e,stroke:#b78bd4,color:#eadcf2;
    class SA,EX a;
    class PR,GU,SH r;
    class BE m;
    class IN i;
```

| Piece | What it does |
|-------|--------------|
| `PRINCIPLES.md` | One page: security > scalability > efficiency > simplicity, the simplicity ladder, PPT-as-a-number, the evidence rule. Paste into your `CLAUDE.md`. |
| `skills/skill-author/` | The skill-authoring standard + a 10-point checklist. Write skills that fire right and name exactly what to read, so one skill is read instead of a dozen files. |
| `skills/examples/` | Two worked skills (`release`, `add-migration`) that pass the standard — the shape to copy. |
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
- The example skills are generic on purpose. Your real skills earn their keep by
  naming *your* repo's exact files — that specificity is the whole point.

## License

Apache-2.0. See `LICENSE`.
