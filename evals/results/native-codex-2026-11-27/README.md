# Native Codex CLI probe

Executed 27 November 2026 with Codex CLI `0.171.0-alpha.13.2` and a project-scoped
copy at `.agents/skills/potato/` in a disposable fixture. Commands used ephemeral
execution, `workspace-write`, skipped the Git-repository check and ignored user
configuration. No trust, rules, approval or sandbox bypass was used.

The first attempt could not initialize the app-server client under the outer
filesystem policy. A bounded retry with host execution permission initialized
and explicitly recognized Potato in its message, but the managed command policy
rejected its file-reading and Python execution attempts. It made no change and
reported that no checks ran. The CLI process exited zero despite the task being
blocked; process success is not task success.

The native run also mentioned other available skills, so it is not an isolated
comparison condition. This establishes an observed invocation response, not
successful native editing, full skill loading, or end-to-end compatibility.
Both attempts and their errors are preserved in the adjacent directories with
local paths redacted. No blocked check is counted as passing.
