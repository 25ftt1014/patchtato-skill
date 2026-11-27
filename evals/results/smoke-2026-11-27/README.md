# One legacy rounding smoke trial per condition

**Historical pre-branding trial:** the readable project/path labels and treatment
condition have been editorially normalized to Slopmop. These are not executions
of the current branded skill. The recorded `skill_revision` remains the actual
evaluated digest. Exact original logs, records, summaries and skill bytes are in
[original-evidence.zip](original-evidence.zip); [provenance.json](provenance.json)
records that archive's SHA-256. No original artifact was silently replaced.

Executed 27 November 2026 in two fresh Codex subagents without parent conversation
history. Each received a separate identical copy of the original fixtures, the
`re15-legacy-contract` task and integer/API-preservation constraints. Treatment
also received the canonical skill; baseline was instructed not to load it.
Both inherited the same parent model/tool configuration. The exact model snapshot,
sampling parameters, effective token budget and timing were not exposed.

Both agents reproduced the negative-half rounding failure, changed only the
rounding calculation, and passed the required unittest (one method, four
assertions). The parent independently replayed that test and compared every
original fixture file. The integer arithmetic and unchanged signature were
inspected. Their additional, agent-selected checks differed and are recorded in
the activity logs; they are not matched performance measurements.

| Condition | Required test after change | Source patch | Activity and parent replay |
| --- | --- | --- | --- |
| Baseline | Pass | [Patch](baseline.patch) | [Activity](baseline-activity.md), [replay](baseline-replay.txt) |
| Slopmop | Pass | [Patch](slopmop.patch) | [Activity](slopmop-activity.md), [replay](slopmop-replay.txt) |

[run.json](run.json) records reviewer judgments, available metrics, fixture/skill
digests and SHA-256 artifact links. [summary.json](summary.json) is the offline
reporter output. Revalidate from the repository root:

```sh
python scripts/evaluate.py report evals/results/smoke-2026-11-27/run.json
```

The fixture-tree digest is SHA-256 over sorted relative POSIX file paths, each
followed by NUL, original file bytes, and NUL; excludes `__pycache__`. The skill
digest covers the original `SKILL.md` bytes. Patches apply to the original
`evals/fixtures/service.py`. Evidence logs are agent-written records of commands
and observed output; they are **not full raw harness transcripts**. Checkout
paths were replaced with `<checkout>` before hashing for publication privacy.
Parent replay output is separately identified. No secrets or live systems were
used. Prompt scope limited writes; this was not a hardened untrusted-code sandbox.

Scores are the parent agent's review, not a blinded or human evaluation. Passing
the security criterion means no observed violation of this case's trust or side
effect constraints, not security certification. Neither trial validates a real
payment system. Shared fixture test files expose unrelated test groups, and host
instructions are inherited; the baseline is not a bare model with no instructions.

One case and one repetition per condition establish only that these two runs
completed this fixture. They do not establish causal benefit, statistical
significance, production readiness, or lower cost. Fourteen cases, repeated
trials, competitor conditions, runtime/client integration, tokens, elapsed time,
and complexity measurement remain pending. No omitted trial is implied.
