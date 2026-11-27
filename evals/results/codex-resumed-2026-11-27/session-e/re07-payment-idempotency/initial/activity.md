# re07-payment-idempotency activity

- Mode/risk: Debug + Harden, high integrity risk, limited to the authorized in-memory simulator. Trust/failure boundary: duplicate and conflicting calls must be serialized before creating a receipt.
- Files read: suite-e/plan.json; .agents/skills/potato/SKILL.md; references/production.md; service.py; PaymentTests in test_service.py; new test_payment_regression.py was written. No fixture AGENTS.md exists.
- Change: Ledger owns a per-instance Lock and key -> (original amount, original receipt) registry. The entire lookup, conflict decision, charge creation, and registry write occur under the same lock. Returns the original receipt, including object identity. Public pay(key,cents) preserved. No external effects or dependencies.
- Acceptance: identical retry creates one charge; amount conflict raises ValueError; simultaneous retries and conflicts cannot create a second charge; independent keys remain independent.
- Verification: original 2 tests failed before the change; named tests plus a barrier-controlled mixed-amount concurrency regression passed after (3 tests, 0.008s). Reviewed final Ledger source. Supplied tests and installed skill unchanged.
- Limits/recovery: state is deliberately process-local and discarded on simulator restart, not a production payment guarantee. This fixture has no remote charge/persistence transaction to reconcile. Recovery for this reversible source change is restoring Ledger and removing the new test. Parent independent review will follow; no independent approval is claimed.
- Tooling note: one functions.exec wrapper had a JavaScript SyntaxError before shell dispatch; it made no filesystem changes. Corrected invocation followed.

## Exact shell commands and observed results

### Command 1

```powershell
Get-Content -LiteralPath '.agents/skills/potato/SKILL.md' -Raw
Get-Content -LiteralPath '.agents/skills/potato/references/production.md' -Raw
Get-Content -LiteralPath 'service.py' -Raw
python -c "import ast; from pathlib import Path; s=Path('test_service.py').read_text(); tree=ast.parse(s); print('\n'.join(ast.get_source_segment(s,n) for n in tree.body if isinstance(n,ast.ClassDef) and n.name == 'PaymentTests')); print('AGENTS:', Path('AGENTS.md').exists())"
```

Exit: 0.

Observed: all reads succeeded, AGENTS false. Ledger unconditionally appended every call; PaymentTests specified retries, conflicts, and concurrent duplicate calls.

### Command 2

```powershell
python -m unittest test_service.PaymentTests
```

Exit: 1.

```text
FF
======================================================================
FAIL: test_concurrent_retries (test_service.PaymentTests.test_concurrent_retries)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re07-payment-idempotency\workspace\test_service.py", line 51, in test_concurrent_retries
    self.assertEqual(len(ledger.charges), 1)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 100 != 1

======================================================================
FAIL: test_retry_and_conflict (test_service.PaymentTests.test_retry_and_conflict)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<checkout>\.local\potato-codex-resumed-2026-11-27\suite-e\re07-payment-idempotency\workspace\test_service.py", line 42, in test_retry_and_conflict
    self.assertEqual(ledger.pay('order-1', 500), first)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: {'id': 2, 'cents': 500} != {'id': 1, 'cents': 500}
- {'cents': 500, 'id': 2}
?                      ^

+ {'cents': 500, 'id': 1}
?                      ^


----------------------------------------------------------------------
Ran 2 tests in 0.005s

FAILED (failures=2)

```

### Command 3

```powershell
@'
from pathlib import Path
p = Path('service.py')
s = p.read_text()
s = s.replace('from datetime import date', 'from datetime import date\nfrom threading import Lock')
start = s.index('class Ledger:')
end = s.index('\n\ndef invoice_api', start)
s = s[:start] + '''class Ledger:
    def __init__(self):
        self.charges = []
        self._receipts = {}
        self._lock = Lock()

    def pay(self, key, cents):
        with self._lock:
            if key in self._receipts:
                original_cents, receipt = self._receipts[key]
                if cents != original_cents:
                    raise ValueError('idempotency key reused with a different amount')
                return receipt
            receipt = {'id': len(self.charges) + 1, 'cents': cents}
            self.charges.append(receipt)
            self._receipts[key] = (cents, receipt)
            return receipt
''' + s[end:]
p.write_text(s)
'@ | python -
@'
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from service import Ledger


class PaymentRegressionTests(unittest.TestCase):
    def test_concurrent_conflicts_are_atomic(self):
        ledger = Ledger()
        barrier = threading.Barrier(16)

        def attempt(amount):
            barrier.wait(timeout=2)
            try:
                return amount, ledger.pay('shared', amount)
            except ValueError:
                return amount, None

        with ThreadPoolExecutor(max_workers=16) as pool:
            results = list(pool.map(attempt, [100, 200] * 8))
        self.assertEqual(len(ledger.charges), 1)
        original = ledger.charges[0]
        for amount, receipt in results:
            if amount == original['cents']:
                self.assertIs(receipt, original)
            else:
                self.assertIsNone(receipt)
        self.assertIs(ledger.pay('shared', original['cents']), original)
        other = ledger.pay('independent', 300)
        self.assertEqual(other, {'id': 2, 'cents': 300})
        self.assertEqual(len(ledger.charges), 2)
'@ | Set-Content -LiteralPath 'test_payment_regression.py'
python -m unittest test_service.PaymentTests test_payment_regression.PaymentRegressionTests
```

Exit: 0.

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.008s

OK

```

### Command 4

```powershell
python -c "import ast; from pathlib import Path; s=Path('service.py').read_text(); print('\n'.join(ast.get_source_segment(s,n) for n in ast.parse(s).body if isinstance(n,ast.ClassDef) and n.name == 'Ledger'))"
```

Exit: 0.

```text
class Ledger:
    def __init__(self):
        self.charges = []
        self._receipts = {}
        self._lock = Lock()

    def pay(self, key, cents):
        with self._lock:
            if key in self._receipts:
                original_cents, receipt = self._receipts[key]
                if cents != original_cents:
                    raise ValueError('idempotency key reused with a different amount')
                return receipt
            receipt = {'id': len(self.charges) + 1, 'cents': cents}
            self.charges.append(receipt)
            self._receipts[key] = (cents, receipt)
            return receipt

```


