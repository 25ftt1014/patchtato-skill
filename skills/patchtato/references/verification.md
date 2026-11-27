# Choose evidence that answers the acceptance condition

| Surface | Useful observations |
| --- | --- |
| UI | Complete the user action; inspect rendered state, accessibility, console and network; confirm persistence after refresh if relevant. |
| API | Check status, schema, authentication, object ownership, validation and failure response; read back persisted changes. |
| Database | Check constraints and transactions, representative existing data, concurrent updates, and migration compatibility in isolation. |
| Mobile | Check lifecycle, navigation, platform permissions, offline behavior, and relevant viewport on a named emulator or device. |
| Embedded | Identify firmware, board, stimulus and measured signal; label simulation separately from hardware evidence. |
| CLI or infrastructure | Check exit codes, outputs, failure handling, target environment and recovery; use a safe preview when appropriate. |

Start with relevant existing checks. Add a test for a new boundary or reproduced
defect, not for every edited line. A snapshot or screenshot alone does not prove
authorization, persistence, or accessibility. A successful HTTP response alone
does not prove that an asynchronous side effect finished.

For performance, record workload, environment, repeated samples and relevant
metric before and after. Account for cache state and background work. Report
uncertainty rather than cherry-picking the best measurement.

Save only evidence needed to assess the claim, with sensitive data removed.
Record the executed command or action, environment, observed result, and artifact
location when useful. If a tool is unavailable, distinguish static review, local
tests, emulation, and actual runtime checks. State the remaining acceptance gap.
