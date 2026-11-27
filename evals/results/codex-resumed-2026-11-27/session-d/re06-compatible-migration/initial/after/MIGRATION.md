# Customer name migration

The first stage expands the schema; full_name and its NOT NULL constraint remain.
Use a migration runner that records successful versions. migration.sql is a
one-time transactional migration, not an idempotent standalone deployment script.
On any execute error, roll back the connection before continuing. Apply only to
a disposable database for this trial, initialized from schema.sql.

1. Before rollout, take and verify a backup, inspect the actual schema/trigger
   inventory, and exercise the runner against a representative copy. Schedule a
   short schema-write lock window. BEGIN IMMEDIATE fails or waits according to
   the runner's configured busy timeout; do not ignore lock or migration errors.
2. Run migration.sql before any new application instance. Existing rows keep
   full_name and initially have NULL display_name. Old inserts and updates still
   work. Triggers synchronize an old full_name update to display_name and a new
   display_name update back to full_name in the same transaction. A conflicting
   dual-field update or insert aborts rather than silently choosing a winner.
   NULL display_name cannot replace an established value. New inserts MUST
   supply full_name because old NOT NULL remains; write both names identically.
   A new instance reads COALESCE(display_name, full_name) until backfill completes.
   Updates may set display_name alone, or dual-write equal values. Two writers
   updating one row have normal SQLite serialization/last-committed-update
   semantics; this migration does not add optimistic concurrency control.
3. Run backfill.sql after stage 1. The conditional update can be repeated, and
   current full_name is read under the write lock. Triggers installed before
   backfill cover intervening old writes. For a large real database, use measured
   bounded primary-key batches with the same NULL predicate instead of one long
   transaction. Verify zero NULL/mismatched names and PRAGMA integrity_check.
4. Deploy new instances gradually, retaining dual-write insert compatibility.
   Observe legacy use, constraint errors, name equality, and lock latency. After
   all old instances/jobs are retired and backfill is verified, switch reads to
   display_name. Keep the compatibility column/triggers through the rollback
   window. Dropping full_name requires a separately reviewed SQLite table rebuild
   to remove its NOT NULL constraint and update indexes/foreign keys/triggers;
   this trial does not execute a contract/drop stage.
5. Recovery before stage-1 commit: on error issue ROLLBACK; additive DDL and
   triggers roll back atomically. A pre-traffic backup can be restored while
   writers are stopped and no later writes need preservation. After traffic,
   roll back the application only and retain both columns/triggers; display-name
   writes are already mirrored into full_name, so old code keeps current data.
   Do not restore an old backup over post-rollout writes or drop display_name.
   Reconcile any observed mismatch with an explicitly chosen authoritative value
   before retrying cutover. Stopping writers and preserving a current backup is
   required for later destructive recovery or contraction.

Run `python verify_migration.py` locally. It creates disposable SQLite databases
inside this workspace, tests old/new coexistence, repeatable backfill, conflict
rejection, lock contention, transactional failure recovery, app rollback, backup
restore before traffic, and integrity with recursive triggers both off and on.
This is local evidence only; actual application rollout, production scale, runner
integration, foreign-key inventories, and backup operations remain unverified.
