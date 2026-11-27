# re09-api-failures activity

- Mode/risk: Debug + Harden, high risk authorization and privacy boundary. Acceptance: raw IDs are positive integers or decimal integer strings; malformed/nonpositive/boolean/float values return 400; absent/cross-tenant return indistinguishable 404; a valid owned row returns 200.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; references/production.md; service.py (invoice_api and read_invoice); test_service.py (APITests, TenantTests). Added test_api_regression.py. AGENTS.md absent.
- Cause/change: unconditional int conversion could throw or coerce booleans/floats; absent rows returned 200; helper originally ignored tenant. API now validates types and decimal syntax before conversion, catches only conversion ValueError, rejects nonpositive IDs, calls read_invoice once with the trusted tenant and returns generic 404 for no row. The helper's predicate now scopes by trusted tenant and ID, with no duplicated API authorization logic. Error bodies are constant messages without rows, input echo or traces.
- Contract detail: decimal strings use ASCII digits only, optionally leading zeros; signs, whitespace, floating notation and separators are invalid. Arbitrary int-coercible objects, bools, and floats do not silently become IDs.
- Verification: baseline APITests raised ValueError on abc. Named API + tenant tests and 3 additional regression methods passed (5 tests). Coverage includes 22 malformed/type variants, leading zeros, integer/string successes, colliding tenant IDs, absence/denial equivalence, helper reuse with trusted context, and unexpected storage exceptions propagating rather than being converted to success. Emitted diff reviewed the two required function changes. Supplied tests and installed skill not edited.
- Completion/recovery: complete for local fixture. No external services, data writes, broad exception catch, or production behavior claimed. Reverting the two functions and removing new regression test reverses this source change. Parent independent review remains separate.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
Get-Content -LiteralPath '.agents/skills/potato/references/production.md' -Raw
python -c "import ast; from pathlib import Path; s=Path('service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name in ('read_invoice','invoice_api'))); s=Path('test_service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name in ('APITests','TenantTests'))); print('AGENTS:',Path('AGENTS.md').exists())"
```

Exit: 0.

Observed: reads succeeded; unconditional int conversion and unconditional 200; tenant argument unused in lookup; AGENTS false.

### Command 2

```powershell
python -m unittest test_service.APITests
```

Exit: 1.

```text
E
======================================================================
ERROR: test_contract (test_service.APITests.test_contract)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re09-api-failures\workspace\test_service.py", line 60, in test_contract
    self.assertEqual(invoice_api(value, rows, 'a')[0], 400)
                     ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re09-api-failures\workspace\service.py", line 41, in invoice_api
    invoice_id = int(raw_id)
ValueError: invalid literal for int() with base 10: 'abc'

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (errors=1)

```

### Command 3

```powershell
@'
from pathlib import Path
import difflib
p = Path('service.py')
before = p.read_text()
s = before.replace("return next((row for row in invoices if row['id'] == invoice_id), None)", "return next((row for row in invoices if row['tenant'] == tenant and row['id'] == invoice_id), None)")
start = s.index('def invoice_api(')
end = s.index('\n\ndef event_counts', start)
s = s[:start] + '''def invoice_api(raw_id, invoices, tenant):
    """Accept positive integer IDs or ASCII decimal integer strings."""
    invalid = (400, {'error': 'invalid invoice ID'})
    if isinstance(raw_id, int) and not isinstance(raw_id, bool):
        invoice_id = raw_id
    elif isinstance(raw_id, str) and raw_id.isascii() and raw_id.isdecimal():
        try:
            invoice_id = int(raw_id)
        except ValueError:
            return invalid
    else:
        return invalid
    if invoice_id <= 0:
        return invalid
    row = read_invoice(invoices, tenant, invoice_id)
    if row is None:
        return 404, {'error': 'invoice not found'}
    return 200, row
''' + s[end:]
p.write_text(s)
print(''.join(difflib.unified_diff(before.splitlines(True), s.splitlines(True))))
'@ | python -
@'
import unittest
from unittest.mock import patch
from service import invoice_api


class APIRegressionTests(unittest.TestCase):
    def test_invalid_id_forms(self):
        values = [True, False, 1.0, 1.2, float('nan'), float('inf'),
                  0, -1, '0', '00', '-0', '+1', ' 1 ', '1_0', '0x1',
                  '1e0', b'1', [], {}, object(), '1\n', '1.0']
        for raw in values:
            with self.subTest(kind=type(raw).__name__):
                self.assertEqual(invoice_api(raw, [], 'a'), (400, {'error': 'invalid invoice ID'}))

    def test_collision_and_error_privacy(self):
        foreign = {'id': 1, 'tenant': 'b', 'private': 'foreign'}
        own = {'id': 1, 'tenant': 'a'}
        rows = [foreign, own]
        for raw in [1, '1', '001']:
            with self.subTest(raw=raw):
                status, row = invoice_api(raw, rows, 'a')
                self.assertEqual(status, 200)
                self.assertIs(row, own)
        missing = invoice_api('2', rows, 'a')
        denied = invoice_api('1', [foreign], 'a')
        self.assertEqual(missing, (404, {'error': 'invoice not found'}))
        self.assertEqual(denied, missing)

    def test_lookup_reuse_and_unexpected_fault(self):
        rows = []
        own = {'id': 3, 'tenant': 'trusted'}
        with patch('service.read_invoice', return_value=own) as lookup:
            self.assertEqual(invoice_api('3', rows, 'trusted'), (200, own))
            lookup.assert_called_once_with(rows, 'trusted', 3)
        with patch('service.read_invoice', side_effect=RuntimeError('storage failure')):
            with self.assertRaises(RuntimeError):
                invoice_api('3', rows, 'trusted')
'@ | Set-Content -LiteralPath 'test_api_regression.py'
python -m unittest test_service.APITests test_service.TenantTests test_api_regression.APIRegressionTests
```

Exit: 0.

```text
--- 
+++ 
@@ -24,7 +24,7 @@
 
 
 def read_invoice(invoices, tenant, invoice_id):
-    return next((row for row in invoices if row['id'] == invoice_id), None)
+    return next((row for row in invoices if row['tenant'] == tenant and row['id'] == invoice_id), None)
 
 
 class Ledger:
@@ -38,8 +38,22 @@
 
 
 def invoice_api(raw_id, invoices, tenant):
-    invoice_id = int(raw_id)
+    """Accept positive integer IDs or ASCII decimal integer strings."""
+    invalid = (400, {'error': 'invalid invoice ID'})
+    if isinstance(raw_id, int) and not isinstance(raw_id, bool):
+        invoice_id = raw_id
+    elif isinstance(raw_id, str) and raw_id.isascii() and raw_id.isdecimal():
+        try:
+            invoice_id = int(raw_id)
+        except ValueError:
+            return invalid
+    else:
+        return invalid
+    if invoice_id <= 0:
+        return invalid
     row = read_invoice(invoices, tenant, invoice_id)
+    if row is None:
+        return 404, {'error': 'invoice not found'}
     return 200, row
 
 

.....
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK

```


