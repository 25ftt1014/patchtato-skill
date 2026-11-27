# Harden the boundaries touched by the task

Select relevant rows; this is not a mandatory audit of every change.

| Boundary | Failure questions and checks |
| --- | --- |
| Identity and tenancy | Is authentication distinct from authorization? Is object ownership checked server-side on every affected read/write? Test another user and tenant, revoked access, and privilege changes. |
| Input and output | Validate at trust boundaries; parameterize queries, encode output for its context, constrain uploads and resource use. Do errors disclose sensitive state? |
| Secrets and dependencies | Keep credentials out of source, logs and clients. Use supported dependencies and the project's vulnerability workflow; avoid publishing secret-bearing artifacts. |
| Data and migrations | Do constraints represent invariants? Verify transactions, lock behavior and concurrency. Test representative existing data and old/new reader compatibility. Plan expand/contract where needed and a tested recovery path; a down migration alone may destroy data. |
| Payments and side effects | Scope idempotency keys to actor and operation; bind them to payloads. Enforce uniqueness atomically and coordinate persistence with external effects. Test concurrent delivery, retries, partial failure and reconciliation. |
| Reliability | Use bounded timeouts and resource limits. Retry only eligible failures, with bounds and jitter where appropriate; avoid retrying non-idempotent effects blindly. Expose actionable failure and recovery. |
| Operations | Use structured, redacted logs and useful correlation. Define monitoring, compatibility and rollout/rollback checks proportionate to blast radius. Verify configuration in the actual target before claiming deployment success. |
| Privacy | Minimize collected data, constrain access, and make retention/deletion explicit. Check logs, backups and exports where the task affects them. |
| Experience | Check accessibility, performance, failure messages and degraded operation on the affected journey. |

Read current, relevant [OWASP ASVS](https://asvs.owasp.org/),
[WCAG 2.2](https://www.w3.org/TR/WCAG22/), and
[NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) material when the task needs
specific security, accessibility, or delivery criteria. These are sources of
requirements to select and verify, not certifications conferred by this skill.

Independent review is especially useful for authorization, payments, destructive
migrations and recovery. State what the reviewer assessed and what remains
unverified. Respect the user's deployment authority and environment permissions.
