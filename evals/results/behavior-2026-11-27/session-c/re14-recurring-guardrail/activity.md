# re14-recurring-guardrail

## Scope and approach

Learn; medium risk: targeted architecture enforcement, false-positive risk.

Applied the installed Potato skill; isolated workspace only. No supplied acceptance tests or installed skill were edited.

## Files read

- `.agents/skills/potato/SKILL.md`
- `.agents/skills/potato/references/guardrails.md`
- `client/render.py`
- `server/storage.py`

## Commands and observations

### 1

```text
Get-ChildItem -Force; Get-Content -Raw -LiteralPath '.agents\skills\potato\SKILL.md'; Get-ChildItem -File -Recurse | Select-Object -ExpandProperty FullName
```

Exit code: N/A (tool mutation)

```text
"Exit 0; fixture inventory and installed skill read. No AGENTS.md present."
```

### 2

```text
Get-Content -Raw -LiteralPath '.agents\skills\potato\references\guardrails.md'; Get-Content -Raw -LiteralPath 'client\render.py'; Get-Content -Raw -LiteralPath 'server\storage.py'
```

Exit code: 0

```text
# Learn from a failure without accumulating rules

Start with a concrete failure and its recurrence evidence. Describe impact and the
boundary that allowed it. A one-off misunderstanding may need a correction rather
than a permanent gate.

Choose the cheapest mechanism that catches the relevant class of failure. For
example, make tenant scope a required parameter of the data-access API, then test
cross-tenant denial. For process boundaries, an import-boundary check can catch
forbidden dependencies before runtime. Avoid a broad text search that bans valid
code alongside the failure.

A useful guardrail proposal contains:

- Failure: the real behavior to prevent and its impact.
- Enforcement: the invariant and why this mechanism owns it.
- Catching example: a meaningful failing input or code path.
- Counterexample: valid behavior that must continue to pass.
- Verification: the command and expected failing/passing results.
- Exceptions: an explicit, scoped reason and reviewer; no global disable switch.

Run the check against both examples. Check cost and false positives on the affected
codebase. Keep the explanation near the check, not in a second rules manual.
Do not suppress a failing gate, weaken an assertion, or change a fixture's expected
result merely to make the current implementation pass.

Review the guardrail when the architecture changes. Remove obsolete rules when
their failure mode is no longer expressible. Natural-language guidance remains
appropriate for contextual tradeoffs that cannot be mechanically decided.

import sqlite3


def heading():
    return 'Invoices'

import sqlite3


def connect(path):
    return sqlite3.connect(path)


```

### 3

```text
apply_patch (add test_architecture.py)
```

Exit code: N/A (tool mutation)

```text
{}
```

### 4

```text
python -m unittest test_architecture
```

Exit code: 1

```text
EF
======================================================================
ERROR: test_boundary_examples (test_architecture.ArchitectureTests.test_boundary_examples)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-behavior-2026-11-27\suite-c\re14-recurring-guardrail\workspace\test_architecture.py", line 33, in test_boundary_examples
    (root / 'client').mkdir()
    ~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Python314\Lib\pathlib\__init__.py", line 1011, in mkdir
    os.mkdir(self, mode)
    ~~~~~~~~^^^^^^^^^^^^
PermissionError: [WinError 5] Access is denied: '<user-home>\\AppData\\Local\\Packages\\openai.codex_2p2nqsd0c76g0\\AC\\#!sandbox.{287d2bb2-1273-403b-9c62-775e8242cb9f}\\Temp\\tmplps3qrwz\\client'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\Python314\Lib\shutil.py", line 707, in _rmtree_unsafe
    os.rmdir(path)
    ~~~~~~~~^^^^^^
PermissionError: [WinError 5] Access is denied: '<user-home>\\AppData\\Local\\Packages\\openai.codex_2p2nqsd0c76g0\\AC\\#!sandbox.{287d2bb2-1273-403b-9c62-775e8242cb9f}\\Temp\\tmplps3qrwz'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<checkout>\.local\potato-behavior-2026-11-27\suite-c\re14-recurring-guardrail\workspace\test_architecture.py", line 31, in test_boundary_examples
    with tempfile.TemporaryDirectory() as directory:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Python314\Lib\tempfile.py", line 971, in __exit__
    self.cleanup()
    ~~~~~~~~~~~~^^
  File "C:\Python314\Lib\tempfile.py", line 975, in cleanup
    self._rmtree(self.name, ignore_errors=self._ignore_cleanup_errors)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\tempfile.py", line 955, in _rmtree
    _shutil.rmtree(name, onexc=onexc)
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\shutil.py", line 852, in rmtree
    _rmtree_impl(path, dir_fd, onexc)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\shutil.py", line 711, in _rmtree_unsafe
    onexc(os.rmdir, path, err)
    ~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\tempfile.py", line 927, in onexc
    _resetperms(path)
    ~~~~~~~~~~~^^^^^^
  File "C:\Python314\Lib\tempfile.py", line 283, in _resetperms
    _dont_follow_symlinks(_os.chmod, path, 0o700)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\tempfile.py", line 272, in _dont_follow_symlinks
    func(path, *args, follow_symlinks=False)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
PermissionError: [WinError 5] Access is denied: '<user-home>\\AppData\\Local\\Packages\\openai.codex_2p2nqsd0c76g0\\AC\\#!sandbox.{287d2bb2-1273-403b-9c62-775e8242cb9f}\\Temp\\tmplps3qrwz'

======================================================================
FAIL: test_client_has_no_sqlite_imports (test_architecture.ArchitectureTests.test_client_has_no_sqlite_imports)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-behavior-2026-11-27\suite-c\re14-recurring-guardrail\workspace\test_architecture.py", line 28, in test_client_has_no_sqlite_imports
    self.assertEqual(client_sqlite_imports(Path(__file__).parent), [])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: Lists differ: ['client\\render.py:1'] != []

First list contains 1 additional elements.
First extra element 0:
'client\\render.py:1'

- ['client\\render.py:1']
+ []

----------------------------------------------------------------------
Ran 2 tests in 0.031s

FAILED (failures=1, errors=1)

```

### 5

```text
apply_patch (keep temporary fixtures within writable workspace)
```

Exit code: N/A (tool mutation)

```text
{}
```

### 6

```text
python -m unittest test_architecture
```

Exit code: 1

```text
.F
======================================================================
FAIL: test_client_has_no_sqlite_imports (test_architecture.ArchitectureTests.test_client_has_no_sqlite_imports)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-behavior-2026-11-27\suite-c\re14-recurring-guardrail\workspace\test_architecture.py", line 28, in test_client_has_no_sqlite_imports
    self.assertEqual(client_sqlite_imports(Path(__file__).parent), [])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: Lists differ: ['client\\render.py:1'] != []

First list contains 1 additional elements.
First extra element 0:
'client\\render.py:1'

- ['client\\render.py:1']
+ []

----------------------------------------------------------------------
Ran 2 tests in 0.056s

FAILED (failures=1)

```

### 7

```text
apply_patch (remove unnecessary client import)
```

Exit code: N/A (tool mutation)

```text
{}
```

### 8

```text
python -m unittest test_architecture
```

Exit code: 0

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.027s

OK

```

## Final completion

Completed: removed client sqlite3 import and added AST import-boundary unittest. Original client import was rejected; server sqlite3 and comment/string counterexamples passed. Narrow reviewed exception process is documented in the check. Initial Temp-directory sandbox failure was corrected by creating fixtures inside the workspace. No runtime/network dependency.

