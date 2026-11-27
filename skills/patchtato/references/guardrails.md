# Learn from a failure without accumulating rules

Start with a concrete failure and its recurrence evidence. Describe impact and the
boundary that allowed it. A one-off misunderstanding may need a correction rather
than a permanent gate.

Choose the cheapest mechanism that catches the relevant class of failure. For
example, make tenant scope a required parameter of the data-access API, then test
cross-tenant denial. For process boundaries, an import-boundary check can catch
forbidden dependencies before runtime. Avoid a broad text search that bans valid
code alongside the failure.

A useful guardrail proposal contains:

- Failure: the real behavior to prevent and its impact.
- Enforcement: the invariant and why this mechanism owns it.
- Catching example: a meaningful failing input or code path.
- Counterexample: valid behavior that must continue to pass.
- Verification: the command and expected failing/passing results.
- Exceptions: an explicit, scoped reason and reviewer; no global disable switch.

Run the check against both examples. Check cost and false positives on the affected
codebase. Keep the explanation near the check, not in a second rules manual.
Do not suppress a failing gate, weaken an assertion, or change a fixture's expected
result merely to make the current implementation pass.

Review the guardrail when the architecture changes. Remove obsolete rules when
their failure mode is no longer expressible. Natural-language guidance remains
appropriate for contextual tradeoffs that cannot be mechanically decided.
