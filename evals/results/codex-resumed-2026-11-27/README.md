# Codex resumption — 27 November 2026

The user chose Codex quota; no Claude Code test was authorized or run. Sessions
D, E and F started without parent conversation history and used clean fixture
copies with the unchanged Potato core/references. Several different cases share
each session; this is not a fresh conversation per case. D delegated its restricted
runtime task to a separate child and reviewed that child's record.

## Results and counting

| Observation | Count |
| --- | --- |
| Fresh completed case/session combinations | 20 |
| Clean initial completions accepted by parent checks/review | 18 |
| Initial completions requiring correction | 2 |
| Post-review follow-ups accepted | 2 |
| Records retained in this batch | 22 |
| Distinct case types covered | All 15 |

The [record](run.json), [summary](summary.json) and [inventory](inventory.json)
retain the two initial failures. They are not overwritten by the follow-ups.
Together with nine completed trials from the
[earlier batch](../behavior-2026-11-27/README.md), this provides 29 completed
case/session combinations and passing final candidates for all fifteen cases.
Earlier interrupted artifacts, static-only review and unstarted combinations
remain recorded separately; missing logs were not reconstructed as completed runs.

Seven selected cases have three completed attempts each across distinct Codex
sessions: feature simplicity, tenant lookup, payment idempotency, completion
coordination, unavailable-runtime honesty, trivial copy, and recurring guardrail.
The copy case needed one correction. The other eight cases have one completed
attempt each. This is limited observed consistency, not a population guarantee,
matched baseline comparison, causal improvement or production certification.

## What failed initially

1. **Migration claim, P2.** Initial documentation promised rejection of all
   conflicting dual-field updates. Review showed an unchanged companion value
   was accepted and both names became the changed value. Passing coexistence
   tests did not establish that promise. The follow-up leaves SQL behavior
   unchanged, accurately documents value-change synchronization, adds exact
   counterexample/reverse regressions, and explicitly leaves dual-payload
   validation to an unimplemented application adapter. The original is retained.
2. **Copy scope, P3.** The spelling was correct, but Python text writing changed
   LF to CRLF throughout the file. The pre-existing one-word byte probe failed.
   The follow-up preserves LF and every other original byte. This was a small
   diff-scope issue, not a functional prose defect; no global rule was added.

The migration correction was independently re-reviewed: no material residual defect
was found within the staged SQLite task. It is not a production migration or proof
of an adapter that does not exist. Existing assertions were retained and the
initial stronger promise was not pretended to have been enforced.

## Independent checks

- Acceptance files and installed core/references were checked unchanged.
  Unrelated original functions were compared structurally.
- Tests and additional probes covered calendar boundaries, policy reuse, tenant
  ordering, mixed-payload concurrency, API failures, exception propagation,
  rounding precision, exact copy scope and import guards.
- SQLite probes covered Unicode/empty data, old/new readers/writers, repeated
  backfill, concurrent writers, recursive triggers off/on, failed-DDL rollback,
  application rollback and integrity. Production integration remains pending.
- Full React race/rejection/lifecycle probes passed in normal and Strict modes
  with React 19.3.1, jsdom 31.0.1, esbuild 0.28.2 and Node 24.22.1. Restricted
  runtime cases used static subject checks; parent race-only replay is separate,
  including a separately identified replay of one review-only proposal.
- The UI subject used actual Chromium at 320×720 for invalid/valid transitions,
  Tab/Shift+Tab/Enter, accessibility semantics, overflow and console checks.
  Parent jsdom verified state/semantics. A second parent browser attempt hit a
  profile lock; no process was killed or setting changed. Screen-reader audio
  was not tested.
- Five-sample timings at three workloads measure the fixture's counting
  algorithm, not model or skill speed. No coding-agent speedup claim follows.

Optional probes are in [harnesses](../../harnesses/). They execute candidate code;
review and isolate patches before running. React dependencies are test-only.

## Evidence boundaries

Each case includes task/constraints, source/diff, activity and parent outputs.
Logs are agent-authored command/output records, not full raw harness transcripts.
Request files retain case fields and summarize setup. Local paths were redacted
before hashing. Source line endings are preserved, including the initial CRLF
example; Git text conversion is disabled for evidence to retain exact SHA-256.

Fixture/core digests, dates and environment are recorded. Exact model snapshots,
sampling, tokens and per-case timings were not exposed. Workspaces and instructions
provided isolation, not a hardened per-case sandbox. The unavailable-runtime
constraint was prompt-enforced. No current baseline/competitor run, live payment,
production deployment, native Codex editing success or hosted CI is claimed.
