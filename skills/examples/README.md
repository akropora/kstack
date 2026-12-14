# Example skills

Worked examples that pass the `skill-author` standard — read them to see the
house style, then adapt or delete. They're deliberately generic (a release cut,
a DB migration); your real skills should name *your* repo's exact files, which
is what makes them worth more than a repo sweep.

- `release/` — cut a tagged release. Shows: footgun guards, smallest-scope
  deploy, a concrete verify, and a `(→ sibling)` cross-ref.
- `add-migration/` — add a schema migration. Shows: an append-only footgun, a
  same-commit rule, and an apply/rollback/apply verify.
