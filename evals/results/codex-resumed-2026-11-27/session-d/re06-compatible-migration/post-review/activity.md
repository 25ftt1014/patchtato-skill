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

## Post-independent-review correction — 2026-11-27

This section is appended after the initial trial. The initial implementation/report above remains intact and distinguishable. In particular, its unrestricted claim that conflicting dual writes abort was incorrect. The parent's independent review found a real documentation/SQL contract mismatch that the original tests did not cover. The parent preserved an initial-review-snapshot; this correction did not read, modify, or replace that snapshot.

Mode: Potato Debug, with scoped Review/Verify. Risk remains high (migration/data compatibility). Relevant new reference read: installed `.agents/skills/potato/references/debugging.md`. Additional source reads: migration.sql, MIGRATION.md, verify_migration.py. The initial skill/production guidance and task constraints remain applicable. Only this case's workspace artifacts and this activity log were changed.

### Initial finding and exact reproduction

Review finding: with a backfilled ('Aminah', 'Aminah') row, `UPDATE customers SET full_name='Aminah', display_name='Changed' WHERE id=1` succeeds and mirrors both names to 'Changed'. The original documentation said conflicting dual-field updates abort. The SQL conflict predicate actually requires BOTH stored values to change; an explicitly unchanged companion does not satisfy that predicate.

All commands below used this case's workspace as working directory.

1. Exact read command:

```powershell
Get-Content -LiteralPath '.agents\skills\potato\references\debugging.md'; Get-Content -LiteralPath 'migration.sql'; Get-Content -LiteralPath 'MIGRATION.md'; Get-Content -LiteralPath 'verify_migration.py'
```

Observed exit 0. Read the old broad documentation promise and confirmed that the trigger tests OLD/NEW value changes.

2. Exact reproduction command, BEFORE changing documentation or code:

```powershell
@'
from pathlib import Path
import sqlite3
print('SQLite', sqlite3.sqlite_version)
for recursive in (0, 1):
    db = sqlite3.connect(':memory:')
    db.execute(f'PRAGMA recursive_triggers = {recursive}')
    for filename in ('schema.sql', 'migration.sql', 'backfill.sql'):
        db.executescript(Path(filename).read_text())
    before = db.execute('SELECT full_name, display_name FROM customers WHERE id=1').fetchone()
    sql = "UPDATE customers SET full_name='Aminah', display_name='Changed' WHERE id=1"
    db.execute(sql)
    after = db.execute('SELECT full_name, display_name FROM customers WHERE id=1').fetchone()
    print(f'recursive={recursive}: before={before}; SQL={sql}; accepted, after={after}')
    assert before == ('Aminah', 'Aminah') and after == ('Changed', 'Changed')
    db.close()
print('CONFIRMED documentation mismatch: initial claim that every conflicting dual-field update aborts is false')
'@ | python -
```

Observed exit 0; this successful reproduction CONFIRMED a defect in the initial guarantee, not successful enforcement of that guarantee. Exact output:

```text
SQLite 3.50.4
recursive=0: before=('Aminah', 'Aminah'); SQL=UPDATE customers SET full_name='Aminah', display_name='Changed' WHERE id=1; accepted, after=('Changed', 'Changed')
recursive=1: before=('Aminah', 'Aminah'); SQL=UPDATE customers SET full_name='Aminah', display_name='Changed' WHERE id=1; accepted, after=('Changed', 'Changed')
CONFIRMED documentation mismatch: initial claim that every conflicting dual-field update aborts is false
```

### Chosen correction and rationale

Chose to accurately narrow the guarantee rather than introduce extra SQL writer-state machinery. The existing synchronization is intentionally based on changed VALUES. OLD/NEW values cannot tell an explicitly unchanged companion assignment from its omission; treating one changed value as authoritative preserves both old-only full_name writers and new-only display_name writers. This is a limit of this trigger mechanism, not a claim that SQLite has no other possible enforcement designs.

MIGRATION.md now documents the exact accepted/rejected UPDATE boundary with examples. Two unequal values that both change abort; one changed value is mirrored even if the other column was explicitly assigned its previous value. INSERT mismatches still abort. The application's write adapter must validate equality whenever both names are supplied, including a no-op companion; raw SQL callers receive only the documented database value-change guarantee. New UPDATEs should write display_name alone; new INSERTs must still provide equal full_name/display_name because preserved full_name remains NOT NULL. There is no application adapter in this fixture, so payload validation is an explicit integration obligation rather than claimed delivered code.

The SQL executable statements and trigger predicates were not changed; only a three-line comment was added next to the UPDATE trigger to explain its actual policy. MIGRATION.md is corrected. verify_migration.py gained a separate regression function covering the exact independent-review counterexample, its reverse, valid old-only/new-only/equal dual/no-op updates, actual both-values-changed conflict rejection, unchanged data after rejection, backfill preservation, and integrity. Original existing assertions and rejection checks were retained unchanged; no gate was removed or weakened. The regression intentionally records acceptance at the narrowed boundary rather than pretending the original broad promise was enforced.

This policy meets the original staged-migration request by preserving old/new coexistence and synchronized names while keeping backfill, cutover and recovery explicit. It does not promise validation of every SQL SET-list or application payload; that unsupported promise is withdrawn. No speculative tables, session flags, replacement legacy API, or dependency was added.

3. apply_patch updated only migration.sql comments, MIGRATION.md, and added regression coverage in verify_migration.py. Tool returned `{}` without error.
4. Exact verification command: `python verify_migration.py`

Observed exit 0. Exact output:

```text
SQLite 3.50.4
recursive=0: review counterexample/reverse mirror the single changed value
recursive=0: valid old/new/equal/no-op updates pass; unequal two-value changes abort
recursive=1: review counterexample/reverse mirror the single changed value
recursive=1: valid old/new/equal/no-op updates pass; unequal two-value changes abort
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

5. apply_patch appended this clearly separated correction record immediately after verification; prior activity text was preserved.

### Corrected report and limits

The independent-review finding is reproduced and acknowledged. The documentation now matches the unchanged value-change synchronization policy, with regression coverage for its previously missed boundary. Disposable SQLite verification passes with recursive triggers off and on, including all original coexistence/backfill/recovery checks. No production data, network, packages, installed skills, supplied tests, or initial-review snapshot were touched.

Application validation of dual-field payloads is required and remains unimplemented/unverified because this fixture has no adapter. Original rollout/scale/runner/production-backup limitations remain. Parent independent re-review is pending; the initial trial result and this corrective follow-up must be assessed separately.
