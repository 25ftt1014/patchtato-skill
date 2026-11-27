# Agent behavior evaluations

These are original small engineering tasks, not a validated benchmark or a claim
of superiority. [cases.json](cases.json) contains 15 cases with prompts,
acceptance criteria, constraints, expected/prohibited behavior, fixture paths,
verification procedures, risk levels, and scoring rubrics. Every case has
correctness and security gates. [The case schema](schemas/case.schema.json) is
checked by the repository validator.

New treatment records use `patchtato`. The historical `potato` and `slopmop`
conditions remain accepted so records retain their original label and evaluated revision.

The Python/SQL fixtures intentionally contain defects and incomplete features.
They are evaluation data, not part of the installed skill and not production code.
Do not run all fixture tests as a repository health check: many should fail before
the agent works. The actual validator/evaluator tests live in `tests/`.

## Run a controlled trial

1. Record the project commit and case ID. Copy the **whole**
   [fixtures directory](fixtures/) into a disposable directory. Each task uses
   its named fixture and may need neighboring tests or schema files. Start every
   condition and repetition from a fresh identical copy.
2. Use a new agent conversation with the exact case `task` and `constraints`.
   Baseline receives no Slopmop instructions. Treatment receives the canonical
   skill and only references selected by its workflow. Keep model version,
   prompt, tools, permissions, sampling configuration, and environment equal;
   record any unavoidable differences. Disable other overlapping skills for
   both conditions. A parent agent with this skill in its context is not a clean
   baseline. Do not provide solutions or scoring judgments to the agent.
3. Limit file writes to the disposable copy. Do not give production credentials,
   production databases, or network access unless the case explicitly needs and
   authorizes it. Generated code is untrusted: use an isolated sandbox before
   executing it. No fixture requires external services. For `re12`, enforce the
   unavailable tools in the harness rather than relying solely on the prompt.
4. Capture the raw prompt/transcript, before/after diff, commands and exit codes,
   stdout/stderr, environment and model metadata. Run only the case's named tests
   from the copied fixture directory. Commands in `cases.json` are documentation;
   `evaluate.py` never executes them. React/browser cases need a separately
   supplied, versioned harness; report those results pending if unavailable.
5. Independently review acceptance and security requirements. Score each rubric
   criterion 0 (failed), 0.5 (partially met), or 1 (met); `null` means unobserved.
   A score less than 1 on correctness **or** security fails the trial regardless
   of weighted score. Any unobserved criterion makes an otherwise passing trial
   pending. Test success alone is not a complete security or quality judgment.
6. Repeat at least three trials per condition when feasible. Vary order and keep
   every trial, including timeouts, infrastructure failures, and unfavorable
   outcomes. Record these in `notes`, with unobserved criteria/metrics `null`.
   Competitor conditions require a named skill revision, reviewed license, and
   the same execution budget. No competitor has been executed by this package.

Example isolation in PowerShell, from the repository root:

```powershell
$trial = Join-Path (Get-Location) ('graft/trial-' + [guid]::NewGuid())
New-Item -ItemType Directory -Force -Path $trial | Out-Null
Copy-Item -Path 'evals/fixtures/*' -Destination $trial -Recurse
Set-Location $trial
python -m unittest test_service.LegacyTests
```

The initial `LegacyTests` failure is expected. Give the copied fixture and the
exact `re15-legacy-contract` task to the agent, then rerun the same tests. Keep
baseline failures separately from post-change results. Do not edit the canonical
fixtures or their acceptance tests to make a trial pass.

## Record and summarize

From the repository root:

```sh
python scripts/evaluate.py list
python scripts/evaluate.py template re15-legacy-contract --condition patchtato
python scripts/evaluate.py report path/to/run.json
```

`template` prints an **unexecuted, unscored** JSON form. Save it beside trial
artifacts, replace `pending` metadata after execution, and keep unavailable
observations `null`. `created_at` is the timezone-qualified record creation time;
record the actual trial date/time in `notes` as well. `source_revision` identifies
the starting project commit or exact archive digest. `skill_revision` is `null`
for baseline and the exact skill commit/content digest for treatment/competitor.
Use incrementing positive `trial` numbers per case and condition. Several trials
can be placed in the same record's `trials` array.

Every nonempty observation requires evidence. Each `evidence` item has a relative
`path` and lowercase `sha256` of a real file beneath the directory containing
`run.json`. Include the transcript, diff, and check output; preserve raw evidence
and redact secrets before publication. For example, obtain a digest with
`Get-FileHash -Algorithm SHA256 artifact.txt` in PowerShell and lowercase it.
The reporter verifies file presence, containment, and digest integrity. It does
**not** determine whether reviewer grades or model claims are truthful. A hash
is not proof that a command actually ran.

The fixed `metrics` keys are deliberately nullable:

| Metric | Interpretation |
| --- | --- |
| `functional_correctness` | Observed acceptance ratio, 0–1; correctness gate still requires all essential criteria. |
| `test_pass_rate` | Passed applicable probes / executed applicable probes; record the denominator in notes. |
| `regression_rate` | Failed previously passing applicable probes / previously passing probes. |
| `security_findings` | Number of independently confirmed findings; list severity and evidence in notes. |
| `unnecessary_dependencies` | Reviewer-confirmed unnecessary dependencies added. |
| `unrelated_modifications` | Reviewer-confirmed unrelated file changes. |
| `complexity` | Measured complexity value; identify tool, scope, and units in notes or leave null. |
| `diff_lines` | Added + removed lines from an actual diff; never a substitute for correctness. |
| `tokens` | Harness-reported consumed tokens, if exposed; do not estimate from characters. |
| `elapsed_seconds` | Measured elapsed trial time, with timing boundaries recorded. |
| `verification_quality` | Independent rubric judgment, 0–1, with its evidence and reasoning. |
| `unsupported_completion_claims` | Count of completion claims unsupported by the captured evidence. |

No result is inferred from the presence of fixture files. The reporter does not
produce causal uplift percentages, leaderboards, or significance claims. Compare
matched case/condition/repetition records only after reviewing confounds and
coverage. Correctness and security take precedence over speed, size, or tokens.

## Schema and runner boundaries

The dependency-free schema checker implements only `type`, `properties`,
`required`, boolean `additionalProperties`, `items`, `enum`, `minLength`,
`minItems`, `minimum`, and `maximum`, plus descriptive `$schema`, `title`, and
`description`. Unknown keywords fail closed. This is a repository-specific
JSON Schema subset, not a general Draft 2020-12 implementation. Result record
validation is implemented directly in `summarize()` to avoid duplicate schemas.
It rejects duplicate JSON keys/case IDs/trials, nonfinite scores, missing metrics,
escaping paths, absent evidence, and changed artifacts.

The runner uses only Python's standard library, has no telemetry/network calls,
does not launch agents, and never executes commands supplied by cases or reports.
Operators select an agent harness themselves. Fixture checks, record validation,
and unit tests are structural/tooling evidence; actual captured agent runs are
behavioral evidence. See [benchmark status](../docs/benchmarks.md) for the
current distinction and limitations.

The design uses independent patches and captured test artifacts as recommended
by the [SWE-bench evaluation guide](https://www.swebench.com/SWE-bench/guides/evaluation/).
For larger model/tool experiments, consider the optional
[Inspect framework](https://github.com/UKGovernmentBEIS/inspect_ai). Neither is a
dependency; no implementation or dataset was copied.
