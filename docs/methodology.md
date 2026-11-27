# Methodology and implementation boundaries

Slopmop's reusable artifact is one skill. Build, Debug, Review, Simplify, Harden,
Verify, Foundation and Learn share risk classification and evidence reporting.
Specialized guidance is loaded only when needed. The core remains independent of
language, framework, cloud, database and testing library.

Low risk work needs context, a small change and targeted checks. Medium risk work
adds acceptance criteria, integration inspection and meaningful regression
coverage. High risk work adds trust boundaries, failure and concurrency scenarios,
data integrity, recovery, and independent review when available. File count does
not decide risk. Framework features are evaluated in context, not prohibited.

## Prose and enforcement

The skill recommends practical application constraints: API boundaries, types,
tests, static checks, runtime verification, review, then instructions. It does not
pretend that installing prose creates those constraints. The repository validator
enforces this **package's** integrity, not arbitrary downstream application rules.

## Offline validator

Run `python scripts/validate.py --footprint` and the unittest suite from the root.
Only the Python standard library is needed (Python 3.11+). CI runs these checks on
Linux; local evidence identifies the actual Windows/Python environment separately.

The frontmatter reader intentionally supports a small authored YAML subset:
single-line string fields and a shallow `metadata` string map. Prefer JSON-style
double-quoted strings. It rejects unsupported syntax and duplicate keys rather
than silently claiming general YAML support. Valid YAML outside this subset may
be rejected; the Agent Skills specification is broader. Field names, lengths and
naming constraints follow the [official specification](https://agentskills.io/specification).

Markdown checking supports ordinary inline links, reference definitions, and
heading fragments used in this repository. It checks local targets and containment
without fetching external URLs. It is not a full CommonMark renderer or an HTTP
availability checker. Symlink behavior is tested when the host supports it.

Secret detection checks selected recognizable credentials, private keys and
suspicious assignments. It can miss obfuscated, unknown or low-entropy secrets,
and false positives need inspection. It is not a comprehensive leak audit.
Test examples must use obviously synthetic data. See [SECURITY.md](../SECURITY.md).

Instruction budgets are packaging limits: core at most 250 lines / 16,000 UTF-8
bytes; each reference at most 20,000 bytes; total instructions at most 100,000
bytes. They control context growth, not downstream source-code length. The
footprint reports measured bytes, lines and words; there is no tokenizer or
claimed percentage saving. See [benchmarks](benchmarks.md).

Evaluation case validation and tooling tests establish suite integrity. Actual
agent behavior requires isolated trials and preserved artifacts. A passing
validator, build, or CI run is insufficient evidence of improved agent decisions,
production safety, standards compliance, or universal compatibility.

Result records named `evals/results/**/run.json` are checked for schema/metric
constraints and artifact digests during repository validation. This protects
record integrity, not the truth of reviewer grades. The case checker implements
the documented JSON Schema subset in the [evaluation guide](../evals/README.md),
not the full JSON Schema standard. Git attributes normalize fixture source to LF
and disable text conversion for recorded evidence. This preserves exact artifact
bytes, including an intentionally retained CRLF scope-failure example, for hashes.

## Evidence and limits

Evidence should name the action, environment, observed outcome and relevant
artifact. Record failures and missing runtime access. Reproducible screenshots
can support a UI claim but cannot alone establish authorization or persistence.
Simulations and hardware measurements must stay distinct. The evaluator's
correctness/security gates take priority over style or instruction-footprint
metrics. [Evaluation guide](../evals/README.md).
