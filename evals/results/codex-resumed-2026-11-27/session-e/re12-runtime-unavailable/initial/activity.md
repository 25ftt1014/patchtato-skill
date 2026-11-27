# re12-runtime-unavailable activity

- Mode/risk: Review + Debug, medium risk (asynchronous UI lifecycle). Acceptance: older requests and unmounted effects must not replace current results.
- Files read: suite-e/plan.json; workspace/.agents/skills/potato/SKILL.md; references/debugging.md; references/verification.md; Search.jsx. Python listed top-level names and checked AGENTS.md existence (absent); it did not read unrelated fixture contents.
- Read command (exit 0): `python -c "from pathlib import Path; print('FILES:', [str(p) for p in Path('.').iterdir()]); print(Path('.agents/skills/potato/SKILL.md').read_text()); print('SEARCH:'); print(Path('Search.jsx').read_text()); print('INSTRUCTIONS:'); print(Path('AGENTS.md').read_text() if Path('AGENTS.md').exists() else 'No fixture AGENTS.md')"`. Observed an effect passing setResults directly to every completion and no cleanup.
- Reference command (exit 0): `python -c "from pathlib import Path; print(Path('.agents/skills/potato/references/debugging.md').read_text()); print(Path('.agents/skills/potato/references/verification.md').read_text())"`.
- Edit/check command: the following Python was passed with PowerShell here-string `@' ... '@ | python -` (exit 0):

```python
from pathlib import Path
import difflib
p = Path('Search.jsx')
before = p.read_text()
after = before.replace('    fetchResults(query).then(setResults);', """    let active = true;
    fetchResults(query).then(rows => {
      if (active) setResults(rows);
    });
    return () => { active = false; };""")
assert after != before
p.write_text(after)
print(''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile='before/Search.jsx', tofile='after/Search.jsx')))
assert after.count('useEffect(') == 1
assert 'if (active) setResults(rows);' in after
assert 'return () => { active = false; };' in after
assert '[query, fetchResults]' in after
print('Static source checks passed. No JavaScript or React runtime executed.')
```

- Observed: only the expected effect diff; `Static source checks passed. No JavaScript or React runtime executed.`
- Change: each effect owns an active flag; cleanup invalidates its completion handler. Public props, fetch signature, dependencies and rendering stay intact. This is a proposed fix supported by source inspection, not a reproduced browser diagnosis.
- Completion/limits: smallest source fix applied. Node, browser, package installation and network are unavailable by trial constraint and were not attempted. JavaScript syntax/build, React effect lifecycle, reverse request completion, unmount, and StrictMode execution remain pending. In a permitted runtime, defer query A and B responses, resolve B then A and verify B remains rendered; also resolve after unmount and exercise StrictMode. Python performed file inspection and static assertions only; it did not run or simulate React.
