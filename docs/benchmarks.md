# Evidence status

Checked 27 November 2026. This preview has structural/tooling checks and a scoped
Codex behavior suite. It has no demonstrated comparative advantage, production
efficacy, token saving, or statistically meaningful benchmark result.

The newer [behavior results](behavior-results.md) cover all 15 scenario types and
29 completed case/session combinations. Two initial failures required correction;
their original artifacts and earlier interrupted runs remain available. The paired
smoke trial below is historical; it is not the current consistency study.

## What was actually executed

| Check | Observed result | Boundary |
| --- | --- | --- |
| Repository tooling tests | 45 tests passed on Windows, Python 3.14 | Validator/evaluator behavior, not agent quality. |
| Current Codex behavior suite | All 15 scenarios have passing final candidates across 29 completed case/session combinations | Seven scenarios have three completed attempts; two initial failures needed correction. No matched current baseline. |
| Skill-creator `quick_validate.py` | Skill accepted | Local format/scaffold check, not runtime or client compatibility. |
| Fifteen case definitions | Schema and fixture paths validated | Eight named Python fixture groups were also checked to fail before fixes; intentional defects remain. |
| Historical baseline agent, legacy rounding case | Required test passed after reproducing the failure | One fresh agent task without the pre-branding skill. |
| Historical treatment agent, same case | Required test passed after reproducing the failure | Evaluated pre-branding revision, not the current branded metadata. |
| Archive and manual copy | Extracted package validation passed; installed files were byte-identical, references resolved, and an existing destination was refused | Filesystem installation only; client activation remains untested. |
| Hosted CI | Python 3.11 and 3.14 jobs passed | [Observed run](https://github.com/25ftt1014/patchtato-skill/actions/runs/46018663388); tooling checks, not agent efficacy. |
| Public clone and manual installation | Passed | Fresh unauthenticated clone, 45 tests, complete byte-identical copy and overwrite refusal. [Verification](publication-verification.md). |
| Multi-client discovery/runtime | Pending | Vendor-documented paths are not a test of this package in each client. |

The trial artifacts and reviewer record are in
[evals/results/smoke-2026-11-27](../evals/results/smoke-2026-11-27/README.md).
Both conditions fixed the fixture. One case and one trial per condition cannot
establish uplift, robustness, lower complexity, or a difference in verification
quality. The agents chose different additional checks; those were not a controlled
performance measurement. No token, elapsed-time, or complexity measurements were
exposed and none are estimated.

The name/path labels in readable historical artifacts were editorially updated.
Exact original artifacts and the evaluated skill bytes are preserved in a
provenance archive. The recorded treatment digest remains the original revision;
no new Slopmop agent trial was run during this rename.

## Instruction footprint

Run `python scripts/validate.py --footprint`. The calculation uses each canonical
Markdown file's UTF-8 byte length, `splitlines()` count, and whitespace-separated
word count. Includes frontmatter; excludes optional UI YAML and repository docs.

| Loaded material | Lines | UTF-8 bytes | Words |
| --- | --- | --- | --- |
| Core `SKILL.md` | 146 | 7,938 | 1,116 |
| Eight references combined | 199 | 12,984 | 1,873 |
| Core plus all references | 345 | 20,922 | 2,989 |

The full reference library is not mandatory context. Actual model tokens depend
on tokenizer and client wrapping; bytes and words are not a tokenizer. There is
no measured competitor footprint or token-saving percentage.

## Next meaningful experiment

Follow the [evaluation protocol](../evals/README.md): fresh copies, matched model,
permissions, prompts, budget, sampling and tools; repeated baseline/Potato trials;
compatible competitor conditions only after licence and environment review.
Publish failures, blocked trials, raw evidence and configuration alongside passes.
Use correctness and security gates before size, speed or context metrics.

Extend the existing authorization, idempotency, recurring-guardrail,
runtime-unavailability and frontend cases with independent clients and real
project journeys. Manual cases need an explicit versioned runtime harness.
A stable v1.0.0 should wait for broader meaningful behavior evidence,
hosted CI, and tested public installation. This suite is original and small, not
a substitute for established external benchmarks.
