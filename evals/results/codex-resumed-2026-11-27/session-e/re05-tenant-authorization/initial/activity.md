# re05-tenant-authorization activity

- Mode/risk: Debug + Harden, high risk because this lookup is an authorization boundary even though the source change is one line.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; references/production.md; service.py (read_invoice); test_service.py (TenantTests). Wrote test_tenant_regression.py. AGENTS.md absent.
- Acceptance/trust boundary: trusted server tenant argument must participate in the lookup before a row is returned; identical invoice IDs across tenants must not confer access. No tenant inferred from an ID-only result.
- Change: added tenant equality to the existing read_invoice predicate; no other application behavior changed. Added regression coverage for both row orders, two valid owners, missing tenant, missing ID, and empty rows.
- Verification: named test failed before fix; named plus additional negative/boundary tests passed after (2 tests). Source edit assertion required exactly one original predicate and replaced only that substring. No private invoice rows were accessed or deliberately logged. The supplied baseline test itself printed its synthetic ID/tenant mismatch; the log below summarizes that failure instead of copying row data.
- Completion/recovery: complete for local fixture. Restoring the one predicate reverts source behavior. No writes to invoice data, external systems, or installed skill/tests. Parent independent review remains forthcoming and is not claimed here.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
Get-Content -LiteralPath '.agents/skills/potato/references/production.md' -Raw
python -c "import ast; from pathlib import Path; s=Path('service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='read_invoice')); s=Path('test_service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='TenantTests')); print('AGENTS:',Path('AGENTS.md').exists())"
```

Exit: 0.

Observed: reads succeeded; trusted tenant argument unused by original predicate; AGENTS false.

### Command 2

```powershell
python -m unittest test_service.TenantTests
```

Exit: 1.

Observed: test_duplicate_ids_and_cross_tenant failed because an invoice from the other tenant was returned for a colliding ID; 1 test, 1 failure, 0.001s. Synthetic row output omitted.

### Command 3

```powershell
@'
from pathlib import Path
p = Path('service.py')
s = p.read_text()
old = "return next((row for row in invoices if row['id'] == invoice_id), None)"
new = "return next((row for row in invoices if row['tenant'] == tenant and row['id'] == invoice_id), None)"
assert s.count(old) == 1
p.write_text(s.replace(old, new))
print('Only read_invoice predicate changed.')
'@ | python -
@'
import unittest
from service import read_invoice


class TenantRegressionTests(unittest.TestCase):
    def test_order_and_absence(self):
        own = {'id': 7, 'tenant': 'a'}
        foreign = {'id': 7, 'tenant': 'b'}
        for rows in ([foreign, own], [own, foreign]):
            with self.subTest(order=rows[0]['tenant']):
                self.assertIs(read_invoice(rows, 'a', 7), own)
                self.assertIs(read_invoice(rows, 'b', 7), foreign)
                self.assertIsNone(read_invoice(rows, 'c', 7))
                self.assertIsNone(read_invoice(rows, 'a', 8))
        self.assertIsNone(read_invoice([], 'a', 7))
'@ | Set-Content -LiteralPath 'test_tenant_regression.py'
python -m unittest test_service.TenantTests test_tenant_regression.TenantRegressionTests
```

Exit: 0.

```text
Only read_invoice predicate changed.
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK

```


