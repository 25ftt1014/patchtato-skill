# Current test results

Checked 27 November 2026. Patchtato is a tested preview, not proven flawless or
universally consistent across models, clients and production systems.

## Repository and installation

- **45 tooling tests pass** on Windows / Python 3.14. They cover metadata,
  links/containment, missing files, artifact integrity, correctness/security gates,
  malformed numbers, large finite weights and secret scanning of module,
  transcript, vector and patch file types.
- The package validator and local skill-creator validator pass. Temporary test
  fixtures stay in the writable checkout without disabling assertions.
- [Filesystem installation checks](installation-check.md) cover complete copies,
  references/licence, overwrite refusal and updates. Public-URL installation and
  hosted CI are now verified; optional CLI installation was blocked by a local hook.
- The [native Codex CLI probe](../evals/results/native-codex-2026-11-27/README.md)
  recognized Potato but managed policy blocked local commands. It is not native
  editing success. Available Codex agents performed the behavioral runs below.

## Completed behavioral coverage

The [initial batch](../evals/results/behavior-2026-11-27/README.md) had nine
completed trials, nine interrupted artifacts, one static-only review and ten
unstarted combinations. Those records remain intact. After the user chose Codex
quota, a [clean resumption](../evals/results/codex-resumed-2026-11-27/README.md)
completed twenty fresh combinations, replacing incomplete planned coverage
without inventing the earlier missing logs.

| Result | Observed evidence |
| --- | --- |
| Completed case/session combinations | 29: nine earlier plus twenty fresh. |
| Distinct scenarios | All fifteen have passing final candidates. |
| Selected repeats | Seven scenario types have three completed attempts each. |
| Clean initial completions | 27 of 29. |
| Corrections after review | Two; initial findings and follow-ups both retained. |
| Comparisons | No current matched baseline or competitor run. |

One migration completion overstated a conflict guarantee. Independent review
caught it; the author corrected the documented boundary and added regressions,
retaining explicit application-integration obligations. Another corrected a typo
but changed LF to CRLF; a follow-up restored exact one-word scope. These tests
found real limits rather than establishing perfection.

Checks cover tenant collisions, concurrent replay/conflicts, API failure/privacy,
calendar boundaries, precision/signatures, policy reuse, root-cause completion,
AST guardrails, SQLite concurrency/recovery, React normal/Strict lifecycle/error
behavior and browser form interactions. The repeated copy case needed feedback
once; three final candidates are not three blind first-pass successes. Results
support a preview within this suite, not a causal improvement, universal reliability,
token saving or production certification.

## Remaining limits

Fresh sessions handled multiple cases each. Logs are agent-authored records, not
complete raw harness transcripts. Exact model snapshots, sampling and tokens were
unavailable. Tool restrictions were instructions, not API capability enforcement.

The UI subject exercised Chromium keyboard/narrow layout/accessibility semantics;
screen-reader audio was not tested. Parent React/jsdom is not visual evidence,
and the second parent browser attempt hit a shared-profile lock. No payment
provider, production database, mobile device or physical hardware was involved.
Native Codex editing and other-client execution remain pending. Hosted CI and
fresh public manual installation pass. [Publication verification](publication-verification.md).

The Claude Code alternative was rejected before execution by automatic approval
review. The user chose Codex; no Claude test was authorized or run.

The owner selected `25ftt1014/patchtato-skill` and approved MIT with copyright
2026 Rancang and contributors. Trials evaluated the Potato revision; the
Patchtato core differs only in name and heading, and all eight references and
trial artifacts remain unchanged. [Rename provenance](../evals/provenance/potato-before-patchtato/README.md).
