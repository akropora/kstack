---
name: release
description: Cut a tagged release from the current branch. Use when asked to "cut a release", "tag a version", "ship vX.Y.Z", or publish a new version. NOT for deploying an untagged branch to a server (that's your deploy skill) and NOT for drafting the changelog prose (write that first, then run this).
---

# release

A release is a tag on a clean tree plus the artifacts built from exactly that
commit — never from a dirty working copy. Cut it once, from `main`, after the
checks pass.

## Read first

Read only what this names, not the repo:
- `CHANGELOG.md` — the top section must already describe the version you're cutting.
- `package.json` / `pyproject.toml` (whichever the repo uses) — the `version` field.

## Steps

1. Confirm the tree is clean and on `main`: `git status --porcelain` must be empty,
   `git branch --show-current` must print `main`.
2. Bump the `version` field to `X.Y.Z` and commit it: `git commit -am "release X.Y.Z"`.
3. Tag the commit: `git tag -a vX.Y.Z -m "X.Y.Z"`.
4. Push commit and tag together: `git push origin main --follow-tags`.

## Don't

- **Never tag a dirty tree** — the tag would not reproduce. Step 1 is the guard.
- **Never retag an existing version.** A shipped tag is immutable; bump the patch
  number instead.

## Verify

`git describe --tags --exact-match` prints `vX.Y.Z` on the pushed commit. The CI
release job (→ your deploy skill) builds from the tag, not the branch.
