# Patchtato

![Patchtato — Write less. Verify more. A goofy potato with patched glasses demands: Show me the tests.](assets/patchtato-banner-v2.png)

**Write less. Verify more.**

An open-source engineering skill by Rancang for **Claude Code, Codex, Cursor,
Gemini CLI, GitHub Copilot, and other coding agents that support Agent Skills**.
Patchtato helps agents make scoped changes, investigate root causes, and report
evidence instead of treating generated code as a finished delivery.

**Preview.** Repository: `25ftt1014/patchtato-skill`. Licensed under MIT,
copyright 2026 Rancang and contributors. [Test status](docs/behavior-results.md) includes interrupted runs
and verification limits. The skill is not proven flawless or universally consistent.

## What it is

Patchtato is Markdown instructions that your coding agent reads when relevant.
It is not a background application, linter, model, or security sandbox. It uses
the agent's existing tools and permissions; installing it does not add quality
gates to your application or guarantee the agent will obey every instruction.

- Build, Debug, Review, Simplify, Harden, Verify, Foundation, and Learn modes.
- Effort proportional to risk: small edits stay small; trust boundaries and
  consequential changes get deeper checks.
- Selective references for debugging, production risk, verification and practical
  guardrails; no requirement to load an entire engineering manual.
- Recurring failures become appropriate API constraints, types, tests, or lint
  rules when justified, rather than an ever-growing list of warnings.

The installed skill requires no API key, subscription of its own, telemetry,
network client, or application dependency. You still need a compatible coding
agent and whatever tools your project requires.

## Install

### Quick start for Claude Code

From your terminal, clone and review the skill, then copy its complete folder:

```sh
git clone https://github.com/25ftt1014/patchtato-skill.git
cd patchtato-skill
python -c "from pathlib import Path; import shutil; shutil.copytree('skills/patchtato', Path.home()/'.claude/skills/patchtato')"
```

The copy refuses an existing installation. Refresh skill discovery, open your
own code project in Claude Code, and try:

```text
/patchtato Review this diff for actionable defects. Do not edit files.
Report the evidence and what remains unverified.
```

Try one task and [share a useful failure or unnecessary work](https://github.com/25ftt1014/patchtato-skill/issues/new?template=agent_failure.md).
The skill itself needs no API key; your coding agent has its own requirements.

### Other clients and installation details

Review [skills/patchtato/SKILL.md](skills/patchtato/SKILL.md) first. Copy the **whole
`skills/patchtato` folder**, including references and LICENSE, into one client
discovery directory. Python is optional if you copy the folder manually.

| Client | Project destination | Personal destination |
| --- | --- | --- |
| Codex | `.agents/skills/patchtato/` | `~/.agents/skills/patchtato/` |
| Claude Code | `.claude/skills/patchtato/` | `~/.claude/skills/patchtato/` |
| Cursor | `.cursor/skills/patchtato/` | `~/.cursor/skills/patchtato/` |
| Gemini CLI | `.gemini/skills/patchtato/` | `~/.gemini/skills/patchtato/` |
| GitHub Copilot | `.github/skills/patchtato/` | `~/.copilot/skills/patchtato/` on supported local surfaces |

On Windows, `~` means your user profile directory. Local personal installations
are not automatically present in cloud sessions. These destinations come from
vendor documentation; all-client runtime compatibility has not been established.
See [compatibility, updates and uninstall](docs/compatibility.md) for sources and limits.

From a reviewed checkout, this Python command installs for your local Codex user
and refuses to overwrite an existing copy:

```sh
python -c "from pathlib import Path; import shutil; shutil.copytree('skills/patchtato', Path.home()/'.agents/skills/patchtato')"
```

Restart or refresh skill discovery. Do not install the same skill in several
active roots. Existing repository instructions and client permissions still apply.

### GitHub installation

Clone the repository:

```sh
git clone https://github.com/25ftt1014/patchtato-skill.git
cd patchtato-skill
```

Then use the copy command above. The optional third-party skills CLI route is:

```sh
npx skills add 25ftt1014/patchtato-skill --skill patchtato -a codex
```

That exact public-URL command is **not yet verified**. `npx` downloads and executes
a third-party tool; manual copying is the simpler auditable route. Requirements
and other clients are documented in [compatibility](docs/compatibility.md).

## Use it

Type these into your coding agent's chat, not your shell:

```text
$patchtato Fix the search results showing an older query. Reproduce the race, keep
the component API, and verify reverse-order responses and request failure.
```

```text
$patchtato Review this diff for correctness, authorization gaps, and regressions.
Report actionable findings with evidence; do not edit files.
```

```text
$patchtato Add an optional owner filter using the existing list implementation.
Keep the current default behavior and avoid introducing a new dependency.
```

Codex uses `$patchtato`; Claude Code uses `/patchtato`; Cursor exposes skills in its
slash menu. Compatible clients may select it automatically, but explicit
invocation makes your intent clear. [The usage guide](docs/usage.md) has examples
for all eight modes, acceptance criteria, and realistic completion reports.

## How it works

The client first sees the skill's name and description. On activation it loads
the core instructions. The agent chooses the mode from your request, inspects the
relevant existing code, and scales verification to blast radius, reversibility,
data sensitivity and operational impact. It loads only useful references, makes
a coherent change, and reports observed checks and remaining uncertainty.

A build is compilation evidence, not proof of a working user journey. Frontend
work needs relevant interaction checks; backend work may need authorization,
failure and persistence checks. If those tools are unavailable, the agent should
say what remains unverified. Instructions influence behavior; they cannot enforce
it mechanically. [Methodology](docs/methodology.md).

## Evidence and limits

Repository tests validate the package and its tooling. Agent trials test behavior.
They are separate. See [behavior results](docs/behavior-results.md),
[installation checks](docs/installation-check.md), and [evaluation protocol](evals/README.md).

Codex testing covers all 15 scenario types: 29 completed case/session combinations,
with seven selected types attempted three times each. Two initial completions
needed review corrections—a migration guarantee and copy-edit line endings.
Passing final candidates and original findings are both retained. Earlier
quota-interrupted records remain separate. This is preview evidence, not proof
of perfection, comparative uplift or universal consistency.

The native Codex CLI recognized the former Potato revision, but managed policy blocked local commands.
Available Codex agents performed the behavioral trials. Native editing, other-client
execution remain pending checks. Hosted CI passes Python 3.11 and 3.14; a fresh
public clone and manual skill installation pass. [Publication verification](docs/publication-verification.md).

## Develop and contribute

Repository tooling uses Python 3.11+ and the standard library:

```sh
python scripts/validate.py --footprint
python -m unittest discover -s tests -v
python scripts/evaluate.py list
```

The validator checks package structure, supported metadata/Markdown subsets,
local links, evaluation records, artifact hashes, size budgets and selected secret
patterns. It is not a complete security scanner. Optional React runtime tests
use separately installed test-only dependencies, not skill dependencies.

Contribute a reproducible failure, a valid counterexample, and evidence for any
new engineering rule. [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) ·
[Research and attribution](docs/research.md) · [Publication plan](docs/publication.md).

The project was prototyped under the Slopmop working name. Historical records and
original artwork retain that provenance; the public candidate is Patchtato in
`patchtato-skill`. No affiliation with similarly named tools or inspiration sources.
The former Potato name overlapped an existing annotation-tool skill;
see the [naming review and limits](docs/naming-review.md). Use this project's full
owner-qualified installation URL to distinguish it. Name availability and
trademark clearance are not claimed.

Licence: [MIT](LICENSE), copyright 2026 Rancang and contributors.

Behavioral trials evaluated the Potato revision. The Patchtato rename changes
the core name and heading only; references and trial evidence are unchanged.
[Rename provenance](evals/provenance/potato-before-patchtato/README.md).
