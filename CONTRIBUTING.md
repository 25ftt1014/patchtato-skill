# Contributing

Small, evidence-backed changes are welcome. Run:

```sh
python scripts/validate.py --footprint
python -m unittest discover -s tests -v
```

For an instruction change, describe the failure it prevents, a realistic example,
why existing guidance is insufficient, a valid counterexample, possible unintended
effects and verification evidence. Prefer a scoped change over a new universal
rule. Keep one canonical instruction and link to selective references.

For validator changes, add tests for a meaningful accepted/rejected invariant and
malformed or missing inputs. Avoid new dependencies without a concrete benefit.
For evaluation results, include configuration and raw artifacts with secrets
removed. Publish unsuccessful and incomplete trials, not just favorable examples.
Do not turn tooling self-checks into agent efficacy claims.

Use the issue templates for bugs, feature ideas, or agent failures. Do not attach
private source, credentials or personal data. Follow [SECURITY.md](SECURITY.md)
for vulnerabilities. No contribution is authorization to access a live system.

Identify any incorporated third-party material and its licence. Do not copy
distinctive instructions or assets without compatible permission and notices.
The proposed project licence is MIT; the owner must approve it before publication.
Keep this notice current once that decision is made.
