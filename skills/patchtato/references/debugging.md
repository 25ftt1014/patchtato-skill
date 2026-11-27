# Debug an observed failure

Capture the action, expected outcome, actual outcome, environment, and relevant
input. Prefer a minimal reproduction; protect secrets and personal data in logs.
If reproduction is expensive, start with the cheapest observation that can
distinguish plausible causes.

Follow the boundary where the result diverges: user event -> state -> request ->
authorization -> persistence -> response -> rendering. Collect the relevant trace,
query, console output, or network response. Use correlation identifiers when
available. Avoid logging entire credentials or sensitive payloads.

Test one useful hypothesis at a time. For example, if a saved setting disappears,
distinguish a failed write, a stale read, and a rendering lifecycle issue before
adding retries. An arbitrary delay cannot establish which boundary is wrong.

For asynchronous state, inspect ownership, cancellation, completion ordering,
cleanup, stale closures, and subscription lifetime. An effect synchronizing with
an external system may be correct; copying derivable state into another effect
can create competing sources of truth.

After the fix, replay the failure and test an adjacent boundary such as empty
input, cancellation, a second request, or an unauthorized actor. Add regression
protection when it catches a meaningful recurrence. If reproduction is unavailable,
record the supporting observations and the test still needed; do not promote a
plausible cause to a verified diagnosis.
