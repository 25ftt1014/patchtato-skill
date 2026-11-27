# Delivery report — 27 November 2026

Prepared **Patchtato 0.1.0-preview.3** by Rancang for the selected public target
`25ftt1014/patchtato-skill`. Owner, repository name and public visibility are selected.
The owner explicitly approved MIT and copyright **2026 Rancang and contributors**
on 27 November 2026. The public repository is created and populated; hosted CI,
a fresh public clone and manual installation pass. [Observed checks](publication-verification.md).

## Package and installation

The prepared archive is `patchtato-skill-0.1.0-preview.3.zip`, with one top-level
directory, `patchtato-skill`. It contains the canonical skill, original SVG mascot,
documentation, examples, evaluation fixtures and preserved evidence, offline
tooling/tests, and GitHub workflow/templates. It excludes private trial workspaces,
caches, environment files, optional test dependencies and the unrelated download
asset. [Installation audit](installation-check.md).

Install the complete **11-file** `skills/patchtato/` directory: core instructions,
eight references, LICENSE and optional client UI metadata. Repository validation
and evaluation tools are development tools, not installed skill dependencies.

From a reviewed extracted checkout, install for your local Codex user:

```sh
python -c "from pathlib import Path; import shutil; shutil.copytree('skills/patchtato', Path.home()/'.agents/skills/patchtato')"
```

This refuses an existing destination. Refresh/restart discovery and invoke
`$patchtato` in the agent's chat. [Usage](usage.md) covers examples for all modes;
[compatibility](compatibility.md) covers client paths, updates and uninstall.
Manual installation from the public URL passes; optional CLI installation was
blocked by a local Trail hook and remains unverified.

## How it works

One stack-agnostic skill selects Build, Debug, Review, Simplify, Harden, Verify,
Foundation or Learn from the request. The agent inspects existing code, scales
effort to risk, loads useful references, makes a scoped change and reports
observed checks and remaining uncertainty. Repeated failures may justify types,
API constraints, tests or lint rules. Installing instructions alone does not
create those controls or guarantee agent compliance.

[Research](research.md) records primary sources and attribution. The methodology
is independently written; source review is not a competitor benchmark or
endorsement. The [naming review](naming-review.md) records former Slopmop
collisions and the existing annotation skill `davidjurgens/potato-skill`. Its
repository basename overlaps this candidate despite a different purpose and
canonical identifier. No legal clearance or affiliation is claimed.

## Verification

- **45 tooling tests pass**, plus offline package and local skill-creator
  validation. Checks cover metadata, links, containment, budgets, evidence hashes,
  selected secret patterns and evaluation correctness/security gates.
- **All 15 scenarios have passing final candidates across 29 completed case/session
  combinations.** Seven selected scenario types have three completed attempts.
  Two initial completions required corrections: a migration guarantee and
  unintended copy-edit line endings. Both initial failures and follow-ups remain.
- Independent checks include Python regressions, React normal/Strict lifecycle
  and error behavior, SQLite concurrency/recovery, and form state/semantics.
  The UI subject exercised Chromium keyboard interaction and narrow layout.
- The extracted archive and complete skill copy pass local validation. Copy
  checks retain references/licence, refuse existing destinations, and preserve
  local edits during backup-and-recopy updates. Raw evidence bytes survive a
  Git index/checkout round trip, including intentional CRLF artifacts.
- Core instructions: **146 lines, 7,938 UTF-8 bytes**; core plus all eight
  references: **20,922 bytes**. These are not tokenizer or savings measurements.

[Current results](behavior-results.md) explain the initial interrupted batch,
resumed trials, corrections and boundaries. Historical paired smoke evidence
remains separate. There is no matched current baseline or competitor run.

## Remaining checks and publication

This is a tested preview, not proof of flawless behavior or universal consistency.
Fresh sessions handled multiple cases; exact model snapshots, sampling and token
measurements were unavailable. Native Codex recognized the former Potato revision but managed policy
blocked editing commands. Other-client execution, screen-reader audio, production
integrations remain unverified. Hosted CI and fresh public manual installation pass.
Secret scanning is heuristic; authored parser/schema subsets are intentionally
limited. No security certification or comparative efficacy is claimed.

With licence/copyright approval recorded, follow [publication.md](publication.md): inspect
the selected target, review the staged package, publish without force-pushing,
verify hosted CI, and test a fresh public clone and the exact installation route.
Use a preview prerelease rather than v1.0.0. [Launch drafts](launch.md) are prepared
material; the owner subsequently authorized all launch channels. Observed posts,
the directory submission and remaining login requirements are in
[launch delivery](launch-results.md).
