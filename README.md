# kstack

**Productivity-per-token.** Skills and small tools that help a coding agent finish more work,
and better work, for the tokens it spends.

Two ideas do most of it:

1. **Name the files.** A good skill tells the agent exactly what to read, so it does not sweep the repo.
2. **Agree on the cheap version first.** A palette before a site, a frame before a render, a plan
   before a migration. Rework is the largest token cost of all.

No personas and no agents managing agents.

## Install

In Claude Code, for yourself, in every repo:

```
/plugin install kstack --marketplace akropora/kstack
```

Or put it in a repo, so everyone who clones it has it:

```sh
git clone https://github.com/akropora/kstack
kstack/init /path/to/your/repo                          # everything
kstack/init /path/to/your/repo --only design-system     # one skill, no guard
```

`init` puts skills in `.claude/skills/`, puts the tools in `kstack/` and adds the guard to
`.claude/settings.json`. It is safe to re-run and never overwrites a skill of yours. The scripts need
Python 3.9 or later. `shots` needs Chrome or Chromium, and `palette from` needs ffmpeg.

## The skills

Ask in your own words; the right one loads.

| Skill | Ask for | What it does |
|-------|---------|--------------|
| `design-system` | "design my landing page", "make this look less AI-generated", "storyboard a launch video" | Asks about your subject and references, shows three directions, writes your system down, builds with it, then looks at its own screenshots. |
| `reel` | "what should I post?", "why did this flop?" | Decides what a piece of content is for, writes the hook, and learns from your own results. |
| `workplan` | "plan this migration", "resume the plan" | A phased plan in one file, with a check that can fail for every phase. |
| `term-plan` | "write a plan my local model can run" | Does the thinking up front, stages the code, and proves the result with a script. |
| `repo-map` | "where does X live?" | One line per file, read live from the repo. |
| `skill-author` | "what skills should this repo have?", "clean up my instructions" | Writes, reviews and lints skills, sets up a repo's first ones from its history, and prunes what your agent loads every turn. |

## A design system that is yours

![A page and a storyboard for an invented wheel builder, made with the design-system skill](docs/example.png)

*An invented bicycle wheel builder, made while testing the skill: the page, then the storyboard for
its reel.*

kstack came out of building one site, and that site's look is not in here. The skill carries the
method: how to read a reference and take its principle, how to compose, what to check. Your subject
supplies the look.

- **References.** Give it sites, images or films. It screenshots them, measures their colours, and
  writes down what it takes from each one and what it leaves alone.
- **Palettes.** `palette` turns two colours into a full set of tokens, light and dark, with every text
  pair at WCAG AA. It warns you when you land on a look everyone has seen, including ours.
- **Questions first.** One round, only what would change the design. Then three directions to choose from.
- **Frames before film.** For video it draws every shot as a real frame on one sheet. You approve
  the frames, then a few seconds of motion, and only then does it render the whole thing.

![The twelve starter palettes](docs/palettes.png)

*The starter palettes (`palette list`). They are places to start; shift them towards your subject.*

## The tools

| Tool | What it does |
|------|--------------|
| `guards/guard-bash.py` | A hook that stops the unrecoverable: `rm -rf` of a root, home or system directory, `mkfs`, `dd` to a device, a flushed firewall, a force-push to main. Bypass with `# kstack:allow`. |
| `shrink <command>` | Runs a noisy command and shortens the output: repeats collapsed, progress dropped, head, tail and error lines kept. |
| `bench` | Measures how much context a task pulls in, with a skill and without. |
| `PRINCIPLES.md` | One page to paste into your `CLAUDE.md`. |

## The number

`bench` on the repo kstack was built in, 2026-12-31:

```
task                   baseline    kstack     saved   ratio
orient (whole repo)   7,500,763     9,597  7,491,166  781.6x
change a site page       95,632    11,284    84,348    8.5x
rotate a gateway key     20,838       396    20,442   52.6x
----------------------------------------------------------
median ratio: 52.6x   (tokens ~= chars/4)
```

Read it for what it is: the size of the text each method puts in front of the model. The baseline is
our estimate of what an agent would read while exploring, and the first row assumes it reads
everything, which no sensible agent does. It is not a bill, and it does not measure whether the work
came out right. List your own tasks in `.kstack-bench.json` (the format is in `bench`) and run
`./bench` in your repo.

## Limits

- The design skill raises the floor and gives you real choices. The taste is still yours: the more
  specific your references and answers, the less it looks like anyone else's.
- The guard reads text. It is a seatbelt, not a sandbox, and it also blocks a heredoc that merely
  contains one of those commands.
- `skills/examples/` shows the shape of a task skill. Your own should name your repo's files; that is
  where the savings come from.

## License

Apache-2.0. See `LICENSE`.
