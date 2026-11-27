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
