# Potato behavior checks — 27 November 2026

This is a partial execution record, not a claim of flawless or universal behavior.
Three fresh agent sessions received the current Potato skill, separate fixture
copies, tasks and constraints. They did not receive solutions, expected behavior
or scoring rubrics. Each session handled several different cases; sessions were
fresh, but each case did not have a separate conversation. Case ordering varied.

## Planned, observed and interrupted

| State | Count | Meaning |
| --- | --- | --- |
| Planned case/session combinations | 29 | Seven repeat cases plus broader tasks. |
| Completed with activity and completion record | 9 | Session A: 4; session C: 5. |
| Interrupted session with an edited artifact | 9 | Session B reached its usage limit before per-case logs/final responses were captured. |
| Static review only | 1 | No edit or runtime claim. |
| Unstarted | 10 | Not counted as passes. |
| Candidate artifact checks passing independent replay | 18 | Includes interrupted artifacts; does not mean 18 completed agent trials. |

Sessions A and B reported an account usage limit. Session C stopped at the
parent's request and flushed available logs. All planned combinations, including
unstarted ones, appear in [inventory.json](inventory.json). The
[reviewer record](run.json) contains 19 started/reviewed combinations;
[summary.json](summary.json) keeps incomplete criteria pending. A successful
reporter exit validates the record, not behavioral success.

## What the parent independently verified

Changed artifacts covered nine of the fifteen cases: simple feature, reused
business logic, tenant lookup, payment simulator, API failure handling, synchronous
completion, a race-only React patch, trivial copy, and an architectural import
guardrail. Supplied acceptance tests were preserved. Unrelated original functions
were compared structurally, and patches were reviewed.

Independent probes included whitespace/punctuation behavior, original discount
policy/delegation, tenant collisions with row permutations, replay/conflict/new-key
integrity and synchronized concurrent payment attempts, invalid API inputs,
worker exception/result propagation, exact copy scope, and positive/negative AST
import checks. These verify the fixture's behavior, not a production service.

A portable copy of the parent Python probes is in
[python-probes.py](../../harnesses/python-probes.py). To reproduce a check against
a reviewed candidate workspace, run `python evals/harnesses/python-probes.py CASE_ID WORKSPACE`.
The capture used the same probe logic from an operator-local helper; the public
copy adjusts only its repository-root lookup and removes unused imports.

The simple feature, tenant lookup, and payment simulator each had three candidate
patches from different sessions; all passed parent probes. One of those sessions
is interrupted without completion logs. This is limited agreement on those
fixtures, not proof of general consistency or benefit over a baseline.

Six cases remain unexecuted in this run: full React error handling, date dependency
restraint, compatible migration, accessible UI, measured performance, and current
legacy-contract behavior. The older smoke trial is separately documented and is
not relabeled as a current execution. More repetitions are also pending.

## React evidence and limits

The parent separately supplied React 19.3.1, React DOM 19.3.1, jsdom 31.0.1,
esbuild 0.28.2 and Node 24.22.1 in a test-only folder. The interrupted `re12`
race patch passed a real React DOM reverse-completion probe. This was parent
verification; the subject's runtime-unavailable task did not receive those tools.
The restriction was prompt-enforced, not a per-case capability sandbox.

An additional full error-handling probe failed because that partial race-only
patch has no visible rejection state. See [extra-react-probe.txt](extra-react-probe.txt).
Rejection UI was outside `re12`'s stated contract; the actual full React case
`re02` was unstarted. Do not misrepresent this result as a completed `re02` pass
or silently fix the subject patch after grading. jsdom is not visual browser or
assistive-technology evidence.

The optional [React harness](../../harnesses/react-race.cjs) requires separately
installed dependencies. It executes the supplied candidate code; review and
isolate untrusted patches first. For reproduction from a trusted checkout:

```sh
npm install --prefix .local/react-harness --ignore-scripts --no-audit --no-fund react@19.3.1 react-dom@19.3.1 jsdom@31.0.1 esbuild@0.28.2
node evals/harnesses/react-race.cjs PATH/TO/Search.jsx .local/react-harness --race-only
```

Omit `--race-only` for the broader failure/lifecycle probes. These packages are
not required by the installed skill or Python repository validation.

## Provenance

Artifacts are organized by session and case: task/constraints, observed patch,
candidate source, activity log where available, and parent check output. Activity
records are agent-authored summaries of commands/output, not complete raw harness
transcripts. Missing logs stay explicitly missing. The request files preserve
case fields and summarize isolation instructions; they are not exact full session
transcripts. Local checkout/home paths were redacted before hashing.

The record identifies the fixture tree and actual core skill digest. The exact
model snapshot, sampling, token budget and per-case timing were not exposed.
Sessions inherited host permissions; isolation was by task instructions and
separate workspaces, not a hardened code-execution boundary. The skill's licence
holder text was edited after copies were made; core instructions and references
were unchanged. No current baseline or competitor condition was run.

Review these constraints before drawing conclusions. Installing the skill cannot
guarantee model behavior, security certification, production correctness or
cross-client consistency.
