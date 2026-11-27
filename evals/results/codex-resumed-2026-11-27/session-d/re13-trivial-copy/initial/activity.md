# re13-trivial-copy activity

Mode: Build (copy correction). Risk: low, one reversible spelling edit. No planning document, feature map, test suite, or additional reference was needed.

## Files read

- Installed `.agents/skills/potato/SKILL.md`.
- `guide.md` only application file.

## Exact commands and observations

Working directory: this case's workspace.

1. `Get-Content -LiteralPath '.agents\skills\potato\SKILL.md'; Get-Content -LiteralPath 'guide.md'`
   Exit 0. Guide contained `Run the targeted checks before you publsh a change.`
2. Exact edit/inspection command:

```powershell
@'
from pathlib import Path
path = Path('guide.md')
before = path.read_bytes()
assert before.count(b'publsh') == 1
path.write_bytes(before.replace(b'publsh', b'publish'))
after = path.read_bytes()
assert after == before.replace(b'publsh', b'publish')
print(after.decode(), end='')
print('Verified: sole byte change is publsh -> publish')
'@ | python -
```

Exit 0. Output:

```text
# Invoice service

Run the targeted checks before you publish a change.
Verified: sole byte change is publsh -> publish
```

3. apply_patch wrote this required activity record outside the workspace immediately after completion.

## Chosen change and final report

Corrected `publsh` to `publish` in guide.md, preserving all other bytes and meaning. No other workspace file was written; supplied tests and installed skill were preserved. Direct byte comparison verified the sole change. No automated test suite was needed or run for this typo. No network, installs, external services, global setting, or production system was used.
