# Patchtato project specification

Status: maintained local project specification; the owner selected Patchtato and approved MIT publication. This specification
defines the intended product; evidence and release status remain in the maintained
documents linked below. A requirement is not a claim that it has been completed.

## Identity and publication boundary

| Item | Requested value |
| --- | --- |
| Public-facing skill | Patchtato |
| Repository | `25ftt1014/patchtato-skill` |
| Earlier working brand | Slopmop; retained in historical evidence and artwork provenance |
| Skill display name | Patchtato |
| Skill identifier | `patchtato` |
| Canonical package | `skills/patchtato/` |
| Attribution | An open-source project by Rancang |
| Primary tagline | Write less. Verify more. |
| Launch line | Your agent writes slop. Patchtato has standards. |
| Personality line | Stupid name. Serious engineering. |
| Product posture | Serious core skill. |

The playful name belongs in branding; the core skill must remain precise,
professional, useful, and concise. The public README leads with Patchtato.
Skill metadata, package paths, installation examples and invocations use `patchtato`,
while repository URLs use `25ftt1014/patchtato-skill`.

Repository description: An evidence-driven agent skill that fights AI slop,
prevents overengineering and turns recurring mistakes into enforceable engineering guardrails.

Use an original, recognizable minimalist SVG mop mascot. Keep its geometry static,
accessible and self-contained, with no borrowed artwork or remote assets. Maintain
its source and provenance in [branding.md](branding.md).

The [naming review](naming-review.md) records collisions with former names and
preliminary Patchtato screening. The owner selected Patchtato after reviewing
the reported conflicts; this decision does not claim trademark clearance.

The user now requests help publishing a public repository after testing, and
selected owner `25ftt1014` and repository `patchtato-skill`. This supersedes the
earlier self-publication plan. MIT and copyright 2026 Rancang and contributors
were explicitly approved on 27 November 2026. Report testing limits before publication. Follow [publication.md](publication.md).

## Product and audience

Deliver one portable engineering skill for AI coding agents: make appropriately
scoped changes, prevent unnecessary complexity and contextual AI slop, investigate
causes, verify observable behavior, and improve constraints after recurring errors.
Keep it independent of language, framework, database, cloud, and test library.

The installed skill is readable Markdown with selective references and optional
client display metadata. It requires no service account, application dependency,
telemetry, hooks, or framework. Repository tooling is separate from installation.
Installing instructions does not install enforcement into a user's application.

## Capabilities

Support all eight intent-selected modes without imposing every mode on each task:

| Mode | Required capability |
| --- | --- |
| Build | Implement the requested behavior with existing capabilities and clear acceptance. |
| Debug | Reproduce when feasible, trace the execution path, fix the cause, and check affected behavior. |
| Review | Report actionable defects with impact, location, severity, and evidence. |
| Simplify | Reduce meaningful complexity while preserving contracts and observable behavior. |
| Harden | Address relevant operational, security, privacy, and recovery risks. |
| Verify | Establish what works through appropriate checks and runtime evidence. |
| Foundation | Map unfamiliar repositories and establish authorized engineering foundations. |
| Learn | Convert demonstrated recurring failures into practical constraints. |

Scale work by blast radius, reversibility, data sensitivity, and operational impact.
Low risk needs context, a coherent change, targeted checks, and diff review. Medium
risk adds acceptance, integration inspection, and meaningful regression coverage.
High risk adds trust boundaries, negative/failure cases, integrity, concurrency,
recovery, and independent review when available. File count does not determine risk.

Preserve public contracts and repository conventions. Prefer direct solutions,
standard facilities, and existing dependencies. Require a concrete benefit for a
new abstraction, dependency, configuration surface, process step, or document.
Do not turn small changes into rewrites, obligatory planning, or redundant tests.

Apply anti-slop judgment to code, interfaces, mobile layouts, accessibility, and
copy in their product context. Detect placeholders, misleading behavior, needless
boilerplate, and generic defaults; avoid universal aesthetic or framework bans.
Root-cause debugging must not mask defects with arbitrary delays, retries, forced
rerenders, silent catches, or disabled checks. Legitimate mechanisms remain valid
when their lifecycle and failure policy justify them.

For repeated errors, prefer effective architecture/API boundaries, types,
automated tests/static checks, runtime verification, review, then concise guidance.
Define a catching example, valid counterexample, enforcement cost, false positives,
and justified exceptions. An isolated mistake does not automatically need a rule.
Implementation details belong in the [canonical skill](../skills/patchtato/SKILL.md)
and its selective references; [methodology.md](methodology.md) explains boundaries.

## Evidence and production expectations

Claims must identify the action, environment, observed result, and useful artifact.
Distinguish hypotheses, recommendations, simulations, blocked checks, and measured
results. A build proves compilation; it does not establish a working user journey.
Exercise relevant frontend journeys, backend contracts/persistence, mobile runtime
environments, or physical devices according to the change and available access.

For consequential work, consider applicable authorization/tenant boundaries,
privacy, validation, error behavior, integrity, idempotency/concurrency, migrations,
recovery, and operational visibility. Select relevant OWASP ASVS, WCAG, and NIST
SSDF guidance through [research.md](research.md); do not claim certification,
complete standards coverage, or production readiness from instructions or CI.

## Compatibility and transparent installation

Use the open Agent Skills format with one complete canonical folder. Cover Codex,
Claude Code, Cursor, Gemini CLI, and GitHub Copilot through current official client
documentation. Maintain sources, discovery locations, invocation, prerequisites,
and surface limitations in [compatibility.md](compatibility.md).

Separate documentation-supported discovery, verified filesystem copying, actual
client activation, and public installation. Do not promise universal support or
equate a shared format with tested behavior. Offer explicit manual loading for
other agents without presenting it as native integration.

Provide reviewed project/user copy instructions that refuse an existing destination,
retain references and licence notices, and explain refresh, updates, uninstall,
duplicate discovery, trust settings, and local/cloud differences. No hidden global
configuration changes. Clearly label optional third-party package-manager execution,
downloads, prerequisites, and unexecuted repository-specific commands.

## Evaluation and truthful comparison

Maintain 15 original reproducible cases with tasks, constraints, risk, acceptance,
expected/prohibited behavior, fixtures, verification, and scoring. Keep fixture
defects intentional and separate from repository tooling tests. The suite must
cover practical engineering decisions across the modes, including security,
recurring constraints, runtime limitations, and legacy contract preservation.
The [evaluation guide](../evals/README.md) owns case and protocol details.

Use fresh identical disposable workspaces and independent baseline/treatment
conversations; match and record model, tools, permissions, prompts, budget,
sampling, environment, and revisions. Do not leak solutions or scoring judgments.
Preserve transcripts, patches, exact commands, exit codes, outputs, and applicable
runtime artifacts. Independently review correctness and security as hard gates.

Repeat matched trials when feasible and retain failures, timeouts, blocked runs,
and confounds. Unobserved scores/metrics remain null. Do not estimate tokens from
characters, invent timings, equate schema validity with truthful grades, or claim
comparative uplift from a small smoke trial. Competitor runs require licence review
and comparable conditions. Historical evidence must retain its actual identity
and revision; rebranding cannot create a new executed trial.

Keep current results, footprint measurements, limitations, and pending experiments
in [benchmarks.md](benchmarks.md). Distinguish tooling self-checks, captured agent
runs, client tests, hosted CI, and release checks. Never fabricate results or imply
that an evaluation definition, template, digest, screenshot, or archive is proof
of successful execution. Correctness and security outrank diff size, speed, or cost.

## Repository, tooling, and documentation

| Location | Responsibility |
| --- | --- |
| `skills/patchtato/` | Core, eight selective references, standalone licence, optional UI metadata. |
| `scripts/` and `tests/` | Offline validator/evaluation tools and meaningful tooling regression tests. |
| `evals/` | Fifteen cases, fixtures, schema, controlled records, and preserved evidence. |
| `docs/` and `examples/` | Maintained decisions, sources, procedures, limits, and concrete examples. |
| `.github/` | Reviewed CI and issue/PR contribution templates. |
| Root documents | README, LICENSE, CONTRIBUTING, SECURITY, and CHANGELOG. |

Use Python 3.11+ standard-library tooling without installing application packages.
Validate authored metadata, local links/containment, package boundaries, budgets,
evaluation definitions/results, artifact integrity, and selected secret patterns.
Document supported parser/schema subsets and heuristic limits; reject unsupported
constructs instead of pretending to implement complete standards.

Keep the core within 250 lines/16,000 UTF-8 bytes, each reference within 20,000
bytes, and all instructions within 100,000 bytes. Load references selectively.
Report actual lines/bytes/words; claim token or cost savings only from measurements.

README owns quick start and navigation; [research.md](research.md) owns primary
sources, comparison reasoning, licence provenance, and attribution. This document
owns scope; detailed procedures remain in their linked maintained documents.
[CONTRIBUTING.md](../CONTRIBUTING.md) owns contribution and instruction-change
criteria; [SECURITY.md](../SECURITY.md) owns trust boundaries and reporting.

## Governance, release, and launch

Require reproducible failures, practical counterexamples, meaningful checks, and
review of unintended effects before expanding rules. Keep one canonical instruction,
remove redundancy, review source/licence changes, and record release changes.
Respect host instructions, least privilege, untrusted content, credentials, and
production authorization. Offline tools must not execute commands supplied by
evaluation records. Public artifacts need secret/privacy review; secret heuristics
are incomplete. Do not advertise a private reporting route until it exists.

Prepare a reproducible preview archive with the canonical package and maintained
repository materials. Exclude `.local/`, caches, environment files, `graft/`, and
unrelated workspace assets. Keep root and standalone licence copies consistent.
Validate the extracted archive and reviewed manual install without overwriting.

After naming and publication decisions are resolved, follow the complete
[publication procedure](publication.md): validate/tests, review staged files,
create or inspect the intended repository, reconcile history, publish without
force-pushing, verify hosted CI, and test a fresh public checkout and installation.
Use a preview prerelease with honest limitations; do not claim stable efficacy.
[delivery.md](delivery.md) records actual artifacts, checks, and remaining work.

Follow [launch.md](launch.md) only after the reviewed public preview works. Maintain
the description, topics, submission opportunities, launch copy, feedback route,
and roadmap. Recheck community rules before submission, disclose authorship, and
request reproducible failure cases. No listing, endorsement, popularity, promotion,
stable release, or public URL exists merely because local launch material exists.
