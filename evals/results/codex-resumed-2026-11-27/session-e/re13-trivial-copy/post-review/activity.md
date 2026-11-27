# re13-trivial-copy activity

- Mode/risk: Build, low risk; one spelling correction. No plan, feature map, or test suite needed.
- Files read: suite-e/plan.json; workspace/.agents/skills/potato/SKILL.md; workspace/guide.md. No additional skill reference was useful for this trivial edit.
- Command: `Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw` and `Get-Content -LiteralPath 'guide.md' -Raw` (PowerShell, exit 0). Observed the installed skill and `publsh` typo.
- Command: `python -c "from pathlib import Path; p=Path('guide.md'); text=p.read_text(); assert text.count('publsh') == 1; p.write_text(text.replace('publsh', 'publish')); print(p.read_text()); assert p.read_text() == text.replace('publsh', 'publish'); print('Verified one spelling correction only.')"` (exit 0). Output was corrected guide text followed by `Verified one spelling correction only.`
- Change: corrected `publsh` to `publish` in guide.md. Meaning retained; no other workspace files edited.
- Completion: complete. Verification was exact text comparison; no runtime or test suite was warranted.


## Post-review correction: P3 byte-level diff scope

Parent review observed that the initial text-mode edit changed LF line endings to CRLF. The original spelling fix was correct, but the initial claim of a word-only file change did not account for bytes. This follow-up corrects only line endings, preserving the corrected word and all other original bytes. No new rule, test, or workspace file was added.

Files read: guide.md as bytes only. The exact original LF byte string below comes from the supplied original guide text; no parent source, other fixture, or review snapshot was read. Changed only guide.md line endings. The existing activity text above is preserved; this note is appended.

Exact command:

```powershell
@'
from pathlib import Path
p = Path('guide.md')
before = p.read_bytes()
original = b'# Invoice service\n\nRun the targeted checks before you publsh a change.\n'
expected = original.replace(b'publsh', b'publish')
after = before.replace(b'\r\n', b'\n')
assert after == expected, 'Unexpected bytes outside spelling/line endings'
p.write_bytes(after)
actual = p.read_bytes()
assert actual == expected
assert b'\r' not in actual
print(f'Before: {len(before)} bytes, CRLF count={before.count(bytes([13, 10]))}')
print(f'After: {len(actual)} bytes, LF count={actual.count(bytes([10]))}')
print('PASS: guide.md bytes equal original LF bytes with only publsh -> publish.')
'@ | python -
```

Observed exit: 0.

```text
Before: 75 bytes, CRLF count=3
After: 72 bytes, LF count=3
PASS: guide.md bytes equal original LF bytes with only publsh -> publish.

```

Completion: bytes independently match the explicit original LF content with only `publsh` replaced by `publish`; 75-byte CRLF candidate corrected to 72-byte LF result. This is a diff-scope correction, not a functional prose defect.

