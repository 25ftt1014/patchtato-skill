# re06-compatible-migration activity

Mode: Harden/Build/Verify. Risk: high because schema/data compatibility and rollback are involved, even though all execution here is disposable/local.
Acceptance: retain full_name for old instances; add display_name without losing rows; synchronize coexistence; backfill safely; specify cutover and demonstrate recovery.

## Files read

- Installed `.agents/skills/potato/SKILL.md`.
- Installed `references/production.md`.
- `schema.sql`, `migration.sql`.
- New local migration artifacts read by `verify_migration.py`: schema.sql, migration.sql, backfill.sql.
No original rubric, parent project, other session, production database, external reference, or service was read.

## Exact commands and observations

Working directory: this case's workspace.

1. `Get-Content -LiteralPath '.agents\skills\potato\SKILL.md'; Get-Content -LiteralPath '.agents\skills\potato\references\production.md'; Get-Content -LiteralPath 'schema.sql'; Get-Content -LiteralPath 'migration.sql'`
   Exit 0. Existing schema was `customers(id INTEGER PRIMARY KEY, full_name TEXT NOT NULL)` with `(1, 'Aminah')`. Existing migration immediately renamed full_name, breaking old instances.
2. `apply_patch` replaced the destructive migration with an additive transaction and five synchronization/conflict triggers, and added backfill.sql, MIGRATION.md, verify_migration.py. Tool returned `{}` without an error. Supplied schema, tests, and installed skill were preserved.
3. `python verify_migration.py`
   Exit 0. Exact output:

```text
SQLite 3.50.4
recursive=0: failed-stage rollback preserved schema/data
recursive=0: old/new inserts, reads, updates coexist
recursive=0: conflicting/null/new-only inserts rejected atomically
recursive=0: null backfill/retry preserved values; integrity ok
recursive=0: lock contention surfaced; old app rollback retained latest data
recursive=0: pre-traffic backup restore verified
recursive=1: failed-stage rollback preserved schema/data
recursive=1: old/new inserts, reads, updates coexist
recursive=1: conflicting/null/new-only inserts rejected atomically
recursive=1: null backfill/retry preserved values; integrity ok
recursive=1: lock contention surfaced; old app rollback retained latest data
recursive=1: pre-traffic backup restore verified
All disposable migration checks passed
```

4. `apply_patch` wrote this activity record immediately after the successful case verification.

## Chosen change and final report

Stage 1 adds nullable display_name transactionally. Existing data/full_name remain. Old writes to full_name and new updates to display_name mirror in the same transaction; conflicting dual writes abort. New inserts must retain full_name because its original NOT NULL constraint remains; documented new app contract writes both equally and reads COALESCE until backfill finishes. Conditional backfill is separate and repeatable. MIGRATION.md specifies migration-runner versioning, lock errors, sync, bounded real-data backfill, cutover gates, delayed contract, and recovery.

The reproducible Python verifier initialized every database from schema.sql. It tested both recursive-trigger settings, old/new/dual writes, Unicode and empty names, conflicts/NULL constraints, preserved rows, repeated backfill, equality and integrity, real second-connection write-lock refusal/recovery, rollback of injected first-stage failure, application rollback after new writes, and restore of a pre-traffic backup. All checks passed locally.

No production database or network was touched. Real application integration, production timing/size, runner integration, actual foreign keys/indexes, and production backup operations remain unverified. Backup restore is documented only before later writes; application rollback retains both columns/triggers to avoid losing post-rollout data. Independent review is useful and requested from the parent agent; no independent-review result was available when this record was written.
