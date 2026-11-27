# re14-recurring-guardrail activity

Mode: Learn/Build/Verify. Risk: low application edit, medium guardrail design because an overly broad ban would reject valid server storage. Recurrence evidence comes from the task's report of repeated review findings; no unsupported historical frequency was inferred.
Acceptance: remove unused client SQLite import; reject future direct/import-from sqlite3 imports recursively under client/; permit server sqlite3; demonstrate catching the original defect; keep reviewed exceptions narrow.

## Files read

- Installed `.agents/skills/potato/SKILL.md`, `references/guardrails.md`.
- `client/render.py`, `server/storage.py`.
- Created test_architecture.py is executed as the check.
No parent project, rubric, other session, solution, network resource, or production data was read.

## Exact commands and observations

Working directory: this case's workspace. apply_patch was used for the edits and activity record; tool results were `{}` without error.

1. `Get-Content -LiteralPath '.agents\skills\potato\SKILL.md'; Get-Content -LiteralPath '.agents\skills\potato\references\guardrails.md'; rg --files client server; rg -n 'sqlite3|^(import|from) ' client server`
   Exit 0. Only client/render.py and server/storage.py were listed. Each imported sqlite3 at line 1; server/storage.py used sqlite3.connect at line 5.
2. `Get-Content -LiteralPath 'client\render.py'; Get-Content -LiteralPath 'server\storage.py'`
   Exit 0. Client import was unused by heading(); server import was used by connect(path).
3. Added test_architecture.py BEFORE fixing the import. `python -m unittest test_architecture`
   Exit 1. `Ran 3 tests in 0.002s`, `FAILED (failures=1)`. Failure was the actual untouched original source: `['client/render.py:1: sqlite3 belongs under server/'] != []`. Two classifier tests passed. This demonstrated the check catching the original mistake rather than only a mock.
4. Removed only the unused client import/leading empty lines. Kept server/storage.py unchanged. Clarified the check's narrow architecture-owner exception process and static-analysis limits in its docstring. Ran:

```powershell
python -m unittest test_architecture
@'
from client.render import heading
from server.storage import connect
assert heading() == 'Invoices'
db = connect(':memory:')
try:
    assert db.execute('select 1').fetchone() == (1,)
finally:
    db.close()
print('Client heading preserved; server sqlite3 import and disposable connection remain allowed')
'@ | python -
```

   Exit 0. `Ran 3 tests in 0.002s`, `OK`. Inline positive check printed `Client heading preserved; server sqlite3 import and disposable connection remain allowed`.
5. apply_patch wrote this record immediately after case verification.

## Chosen change and final report

The small unittest check recursively parses Python files under client/ using ast and rejects direct, aliased, import-from, submodule and nested sqlite3 import statements. It checks syntax rather than text, so comments/strings/unrelated modules do not trigger it. The server tree is outside the ban; its existing import and actual in-memory connection still work. The client heading is unchanged. No whole-repository ban, hook, global setting, CI configuration, package install, or skill modification was introduced.

Run `python -m unittest test_architecture` in the normal check workflow. The original client violation failed; the corrected tree plus syntax-form/false-positive checks passed. A future exception requires architecture-owner approval for one exact path/import, with rationale, owner, expiry and regression coverage; no global disable or directory wildcard is allowed. No exception currently exists.

This targets direct Python import statements only; dynamic import calls, re-exports through other modules, and other storage libraries are explicitly outside this small rule. Existing project CI integration is not established by this fixture. Supplied tests and installed skill remain unchanged. SQLite execution was only an in-memory disposable server capability check; no production or external system was accessed.
