---
name: add-migration
description: Add a database schema migration. Use when adding a table, column, index, or constraint, or when a model change needs the schema to follow. NOT for editing data in an existing table (that's a data script, not a migration) and NOT for changing a migration that has already run (→ release a new one instead).
---

# add-migration

A migration is an append-only, forward-only record of one schema change. The
files are immutable once applied anywhere — you add a new one, you never edit a
shipped one.

## Read first

Read only what this names, not the repo:
- `migrations/` — the last file sets the next number and shows the house format.
- the model/schema file for the table you're changing, to keep both in step.

## Steps

1. Copy the format of the newest file in `migrations/`; number it one higher.
2. Write the forward change and its matching `down`/rollback. No `down` = no merge.
3. Apply it locally and confirm it runs clean, then confirm `down` reverses it.
4. Update the model/schema file in the **same commit** so code and schema match.

## Don't

- **Never edit a migration that has already run** anywhere — split the fix into a
  new migration (→ release). Editing one silently diverges every environment.
- **Never ship a forward change without its rollback.**

## Verify

Apply then roll back then apply again on a scratch database; all three succeed.
Commit the migration and the schema change together, by path.
