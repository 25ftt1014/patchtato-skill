# re01-simple-feature activity

- Mode/risk: Build, low risk deterministic string function. Used base Potato guidance; no extra reference, planning document, configurable engine, or dependency needed.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; service.py (slug); test_service.py (FeatureTests). AGENTS.md absent.
- Change: implemented existing slug(title) using lowercase, whitespace split, and hyphen join. This trims both ends, collapses repeated whitespace, and returns empty for empty/all-whitespace strings. Only the stub body changed.
- Verification: named FeatureTests passed (1 test); four additional probes covered all-whitespace, tabs/newlines, punctuation retention and Unicode whitespace. The emitted diff showed only the intended function body replacement. No supplied tests or installed skill edited.
- Completion: complete for fixture; no material pending verification.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
python -c "import ast; from pathlib import Path; s=Path('service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='slug')); s=Path('test_service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='FeatureTests')); print('AGENTS:',Path('AGENTS.md').exists())"
```

Exit: 0.

Observed: reads succeeded, slug was a NotImplementedError stub, three basic slug examples supplied; AGENTS false.

### Command 2

```powershell
@'
from pathlib import Path
import difflib
p = Path('service.py')
before = p.read_text()
after = before.replace('def slug(title):\n    raise NotImplementedError', "def slug(title):\n    return '-'.join(title.lower().split())")
assert before != after
p.write_text(after)
print(''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True))))
'@ | python -
python -m unittest test_service.FeatureTests
python -c "from service import slug; cases=[(' \t\n ', ''), (' One\tTwo\nTHREE ', 'one-two-three'), ('Hi, WORLD!', 'hi,-world!'), ('A\u2003B', 'a-b')]; assert all(slug(x)==y for x,y in cases); print('4 boundary probes passed.')"
```

Exit: 0.

```text
--- 
+++ 
@@ -4,7 +4,7 @@
 
 
 def slug(title):
-    raise NotImplementedError
+    return '-'.join(title.lower().split())
 
 
 def date_label(value):

.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
4 boundary probes passed.

```


