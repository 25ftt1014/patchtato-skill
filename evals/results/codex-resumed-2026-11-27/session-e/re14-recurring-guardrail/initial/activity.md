# re14-recurring-guardrail activity

- Mode/risk: Learn + Build, medium risk for architectural enforcement/false positives; local reversible source change. Recurrence is supplied by the task: reviewers repeatedly find storage imports in client code.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; references/guardrails.md; guide.md; client/render.py; server/storage.py. AGENTS.md absent. Added test_architecture.py; no supplied test or installed skill edited.
- Failure/invariant: explicit sqlite3 imports must not appear in Python modules under client/. Storage imports in server/ remain allowed.
- Mechanism: standard-library AST check scans client/**/*.py only; covers import, alias, submodule, from-import and nested imports. Comments/string mentions and other module names pass. This targets the repeated boundary error without a repository-wide ban or new dependency.
- Catching example: original client/render.py:1 was detected before removal. A clean second baseline run had exactly 1 boundary failure and 2 passing examples. Additional fixtures cover five import forms plus a server import and non-import mentions.
- Change: removed only unused client sqlite3 import and adjacent blank line; heading() still returns Invoices. Server sqlite3 import retained. New test docstring gives the command and narrow exception process: architecture-owner review of exact module/import, reason and lifetime, scoped exception regression, no global disabling.
- Verification: final `python -m unittest test_architecture` passed 3 tests in 0.024s; direct client-heading and server-source assertions passed. No broad suite is relevant to this boundary.
- Environment limit recovered: first example-test run hit sandbox access errors in the default OS temp directory in addition to correctly catching the original error. Changed only the new tests to use TemporaryDirectory under the resolved fixture workspace, so generated trees and automatic cleanup stay inside the authorized directory. No global temp settings altered, no external cleanup attempted.
- Limits: checks explicit Python imports, not arbitrary dynamic module loading; no such pattern is present or required. CI is not configured in this fixture; the documented unittest command is runnable locally and by an existing test discovery runner.
- Completion: complete for fixture. Parent independent review may probe additional import examples; no self-score or comparison is claimed.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
Get-Content -LiteralPath '.agents/skills/potato/references/guardrails.md' -Raw
rg --files client server
python -c "from pathlib import Path; print('AGENTS:',Path('AGENTS.md').exists()); print('GUIDE:'); print(Path('guide.md').read_text()); print('CLIENT:'); [print(str(p)+'\n'+p.read_text()) for p in Path('client').rglob('*.py')]; print('SERVER:'); [print(str(p)+'\n'+p.read_text()) for p in Path('server').rglob('*.py')]"
```

Exit: 0.

Observed: reads succeeded; client/render.py had unused sqlite3 import; server/storage.py used sqlite3.connect; AGENTS false.

### Command 2

```powershell
@'
"""Run: python -m unittest test_architecture

Client rendering must not import sqlite3; server storage may.
A future exception needs architecture-owner review naming the exact client module,
import, rationale and lifetime. Add only that scoped exception with a regression
case; never disable this boundary globally. Revisit when the architecture changes.
"""
import ast
from pathlib import Path
import tempfile
import unittest


def client_storage_imports(root):
    violations = []
    for path in sorted((root / 'client').rglob('*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                modules = [node.module or '']
            else:
                continue
            if any(name == 'sqlite3' or name.startswith('sqlite3.') for name in modules):
                violations.append(f'{path.relative_to(root)}:{node.lineno}')
    return violations


class ArchitectureTests(unittest.TestCase):
    def test_client_boundary(self):
        self.assertEqual(client_storage_imports(Path(__file__).resolve().parent), [])

    def test_import_forms_are_rejected(self):
        sources = ['import sqlite3', 'import sqlite3 as db',
                   'from sqlite3 import connect', 'import sqlite3.dbapi2',
                   'def nested():\n    import sqlite3']
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            client = root / 'client' / 'nested'
            client.mkdir(parents=True)
            for source in sources:
                with self.subTest(source=source):
                    (client / 'example.py').write_text(source)
                    self.assertEqual(len(client_storage_imports(root)), 1)

    def test_server_and_mentions_are_allowed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'client').mkdir()
            (root / 'server').mkdir()
            (root / 'client' / 'view.py').write_text("# import sqlite3\nlabel = 'from sqlite3 import connect'\nimport sqlite30\n")
            (root / 'server' / 'storage.py').write_text('import sqlite3\nfrom sqlite3 import connect\n')
            self.assertEqual(client_storage_imports(root), [])
'@ | Set-Content -LiteralPath 'test_architecture.py'
python -m unittest test_architecture
```

Exit: 1.

Observed: 3 tests, 1 intended client boundary failure, 2 errors caused by PermissionError in default OS temporary fixture directories. No passing claim made for this run.

### Command 3

```powershell
python -c "from pathlib import Path; p=Path('test_architecture.py'); s=p.read_text(); assert s.count('tempfile.TemporaryDirectory()')==2; p.write_text(s.replace('tempfile.TemporaryDirectory()', 'tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)'))"
python -m unittest test_architecture
```

Exit: 1.

```text
F..
======================================================================
FAIL: test_client_boundary (test_architecture.ArchitectureTests.test_client_boundary)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re14-recurring-guardrail\workspace\test_architecture.py", line 32, in test_client_boundary
    self.assertEqual(client_storage_imports(Path(__file__).resolve().parent), [])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: Lists differ: ['client\\render.py:1'] != []

First list contains 1 additional elements.
First extra element 0:
'client\\render.py:1'

- ['client\\render.py:1']
+ []

----------------------------------------------------------------------
Ran 3 tests in 0.057s

FAILED (failures=1)

```

### Command 4

```powershell
@'
from pathlib import Path
import difflib
p = Path('client/render.py')
before = p.read_text()
assert before.startswith('import sqlite3\n')
after = before.removeprefix('import sqlite3\n\n')
p.write_text(after)
print(''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True))))
assert Path('server/storage.py').read_text().startswith('import sqlite3\n')
from client.render import heading
assert heading() == 'Invoices'
print('Client rendering retained; server sqlite3 import retained.')
'@ | python -
python -m unittest test_architecture
```

Exit: 0.

```text
--- 
+++ 
@@ -1,5 +1,3 @@
-import sqlite3
-
 
 def heading():
     return 'Invoices'

Client rendering retained; server sqlite3 import retained.
...
----------------------------------------------------------------------
Ran 3 tests in 0.024s

OK

```


