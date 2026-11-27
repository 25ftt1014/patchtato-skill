# re04-business-logic activity

- Mode/risk: Debug + Simplify, medium risk business calculation; local deterministic logic. Acceptance: quotes use the same existing discount and rounding as invoices, while invoice behavior remains unchanged.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; references/minimalism.md; service.py (discount_total, invoice_total, quote_total); test_service.py (DuplicationTests). AGENTS.md absent.
- Cause/change: quote duplicated a divergent 80 percent policy; invoice already delegates to discount_total (90 percent with integer floor). Changed only quote_total to call that same helper. No new policy, abstraction, dependency, invoice edit, or rounding change.
- Verification: baseline named test failed (799 versus 899). Named test passed after. Eight rounding/large-integer probes checked members and nonmembers against explicit expected values. Diff and exact remaining-text assertion confirmed only quote calculation changed. Supplied tests and installed skill untouched.
- Completion: complete for fixture; no external invoice/payment system involved.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
Get-Content -LiteralPath '.agents/skills/potato/references/minimalism.md' -Raw
python -c "import ast; from pathlib import Path; s=Path('service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name in ('discount_total','invoice_total','quote_total'))); s=Path('test_service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name=='DuplicationTests')); print('AGENTS:',Path('AGENTS.md').exists())"
```

Exit: 0.

Observed: reads succeeded; invoice calls discount_total, quote uses a separate 80 percent formula; AGENTS false.

### Command 2

```powershell
python -m unittest test_service.DuplicationTests
```

Exit: 1.

```text
F
======================================================================
FAIL: test_same_policy (test_service.DuplicationTests.test_same_policy)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re04-business-logic\workspace\test_service.py", line 28, in test_same_policy
    self.assertEqual(quote_total(cents, member), invoice_total(cents, member))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 799 != 899

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (failures=1)

```

### Command 3

```powershell
@'
from pathlib import Path
import difflib
p = Path('service.py')
before = p.read_text()
old = 'def quote_total(cents, member):\n    return cents * 8 // 10 if member else cents'
new = 'def quote_total(cents, member):\n    return discount_total(cents, member)'
assert before.count(old) == 1
after = before.replace(old, new)
p.write_text(after)
print(''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True))))
assert before.replace(old, '') == after.replace(new, '')
print('Only quote calculation changed; invoice and discount helper untouched.')
'@ | python -
python -m unittest test_service.DuplicationTests
python -c "from service import quote_total,invoice_total; cases=[(2,1),(5,4),(9,8),(10,9),(11,9),(15,13),(101,90),(100000000000000000001,90000000000000000000)]; assert all(quote_total(c,True)==expected and invoice_total(c,True)==expected and quote_total(c,False)==c and invoice_total(c,False)==c for c,expected in cases); print('8 rounding/large-integer cases passed for members and nonmembers.')"
```

Exit: 0.

```text
--- 
+++ 
@@ -20,7 +20,7 @@
 
 
 def quote_total(cents, member):
-    return cents * 8 // 10 if member else cents
+    return discount_total(cents, member)
 
 
 def read_invoice(invoices, tenant, invoice_id):

Only quote calculation changed; invoice and discount helper untouched.
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
8 rounding/large-integer cases passed for members and nonmembers.

```


