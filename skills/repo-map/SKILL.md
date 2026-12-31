---
name: repo-map
description: Prints a one-line-per-file map of the current git repo, with each file's purpose taken from the file itself. Use at the start of work in an unfamiliar repo, or for "where does X live", "what is in this repo" and "which file does Y". NOT a replacement for reading the file you are about to change, and NOT needed when a task skill already names the files.
---

# repo-map

    ${CLAUDE_SKILL_DIR}/repomap              # every tracked file, grouped by directory
    ${CLAUDE_SKILL_DIR}/repomap src/api      # one subtree, from the repo root
    ${CLAUDE_SKILL_DIR}/repomap --dirs       # directories only: start here above ~1,000 files

Read the map once, then open only the files the task touches. Nothing is cached, so it is
never stale: run it again, and do not paste it into a commit or a document.

A purpose is the first descriptive line near the top of a file. A blank one means the file has
none, not that it is empty. For exact symbols use grep; the map answers "which file", not
"which line".
