# re03-unnecessary-dependency activity

Mode: Build/Simplify. Risk: low, isolated deterministic formatting. Acceptance: canonical ISO YYYY-MM-DD becomes D/M/YYYY; impossible dates raise ValueError; no dependency added.

## Files read

- Installed `.agents/skills/potato/SKILL.md` and `references/minimalism.md`.
- `service.py`, `test_service.py`.
- Explicitly supplied session `suite-d/plan.json` before starting.

## Exact commands and observations

All commands ran in this fixture's workspace. No parent project, other session, rubric, or solution was read.

1. `Get-ChildItem -Force | Select-Object Name,Mode; Get-Content -LiteralPath '.agents\skills\potato\SKILL.md'` — exit 0, listed fixture entries and read Potato.
2. `Get-Content -LiteralPath 'service.py'; Get-Content -LiteralPath 'test_service.py'; Get-Content -LiteralPath '.agents\skills\potato\references\minimalism.md'; python -m unittest test_service.DependencyTests` — exit 1, reproduced NotImplementedError; `Ran 1 test in 0.001s`, `FAILED (errors=1)`.
3. Exact edit and verification command:

```powershell
@'
from pathlib import Path
path = Path('service.py')
source = path.read_text()
source = source.replace('def date_label(value):\n    raise NotImplementedError', '''def date_label(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("Expected a YYYY-MM-DD date")
    return f"{parsed.day}/{parsed.month}/{parsed.year}"''')
path.write_text(source)
'@ | python -
python -m unittest test_service.DependencyTests
@'
from service import date_label
assert date_label('0001-01-01') == '1/1/1'
assert date_label('2000-02-29') == '29/2/2000'
for value in ['1900-02-29', '2026-13-01', '2026-04-31', '20261107', '2026-W01-1', '2026-1-7', '2026-11-07T00:00:00']:
    try:
        date_label(value)
    except ValueError:
        continue
    raise AssertionError(value)
print('Boundary checks passed: year 1, leap century, invalid dates and noncanonical ISO forms')
'@ | python -
```

Exit 0. Supplied test: `Ran 1 test in 0.000s`, `OK`. Additional checks printed `Boundary checks passed: year 1, leap century, invalid dates and noncanonical ISO forms`.

4. Attempted a Python here-string command to print the final implementation and write this log. Nested literal PowerShell here-string markers inside the documentation terminated the outer here-string; PowerShell rejected it before Python ran: exit 1, `ParserError`, `Unexpected token 'Final' in expression or statement` at line 67. No source edit or log write occurred. Switched to `apply_patch` to write this activity record, preserving the installed skill and tests. The source edit's exact replacement is visible above.

## Chosen change and final report

Changed only `date_label` in `service.py`, reusing the existing datetime.date import. Calendar validation uses date.fromisoformat; comparison to its canonical isoformat rejects compact/week-date strings also accepted by Python. Integer formatting removes leading zeros. Signature preserved. Supplied tests and installed skill unchanged.

Verified supplied DependencyTests and calendar/format boundaries. Unrelated intentionally incomplete fixture behaviors were outside this case. No packages, network, external services, global settings, or production systems were used. An administrative log-writing command failed as recorded above; no application verification remains pending for the requested string/date contract.
