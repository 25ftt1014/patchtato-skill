# Review a concrete change

Read the diff, callers, contracts, and relevant checks. Trace changed behavior
across integration boundaries. Distinguish a demonstrated defect from a question
that requires runtime evidence.

Prioritize by impact and likelihood: security or data loss first, broken behavior
and regressions next, then material maintainability problems. Follow the project's
severity scheme when one exists. Avoid speculative warnings with no plausible
execution path and aesthetic findings disconnected from project conventions.

For each actionable finding, identify the location, triggering condition,
consequence, and evidence. Explain why a current check misses it when relevant.
Keep any suggested fix scoped; do not imply that a particular rewrite is required
when several sound fixes exist.

Look for unauthorized contract changes, misplaced business rules, unnecessary
dependencies, concealed errors, invalid trust assumptions, concurrency gaps, and
unsupported completion claims. UI checks should use the actual design and user
journey rather than a universal style preference.

If no material findings are supported, say so and describe the verification
limits. Do not invent problems to make the review look thorough. Reviewing a
change does not authorize editing it or merging it.
