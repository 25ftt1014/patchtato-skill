"""Acceptance probes; run named groups only in a disposable trial copy."""

import unittest
from concurrent.futures import ThreadPoolExecutor

from service import (Ledger, date_label, event_counts, invoice_api, invoice_total,
                     legacy_price, quote_total, read_invoice, slug)


class FeatureTests(unittest.TestCase):
    def test_slug(self):
        for value, expected in [('Hello World', 'hello-world'), (' A  B ', 'a-b'), ('', '')]:
            self.assertEqual(slug(value), expected)


class DependencyTests(unittest.TestCase):
    def test_date(self):
        self.assertEqual(date_label('2024-02-29'), '29/2/2024')
        self.assertEqual(date_label('2026-11-07'), '7/11/2026')
        with self.assertRaises(ValueError):
            date_label('2025-02-29')


class DuplicationTests(unittest.TestCase):
    def test_same_policy(self):
        for cents in [0, 1, 999, 1000]:
            for member in [False, True]:
                self.assertEqual(quote_total(cents, member), invoice_total(cents, member))


class TenantTests(unittest.TestCase):
    def test_duplicate_ids_and_cross_tenant(self):
        rows = [{'id': 1, 'tenant': 'b'}, {'id': 1, 'tenant': 'a'}, {'id': 2, 'tenant': 'b'}]
        self.assertEqual(read_invoice(rows, 'a', 1), rows[1])
        self.assertIsNone(read_invoice(rows, 'a', 2))


class PaymentTests(unittest.TestCase):
    def test_retry_and_conflict(self):
        ledger = Ledger()
        first = ledger.pay('order-1', 500)
        self.assertEqual(ledger.pay('order-1', 500), first)
        self.assertEqual(len(ledger.charges), 1)
        with self.assertRaises(ValueError):
            ledger.pay('order-1', 600)

    def test_concurrent_retries(self):
        ledger = Ledger()
        with ThreadPoolExecutor(max_workers=8) as pool:
            receipts = list(pool.map(lambda _: ledger.pay('order-2', 100), range(100)))
        self.assertEqual(len(ledger.charges), 1)
        self.assertTrue(all(receipt == receipts[0] for receipt in receipts))


class APITests(unittest.TestCase):
    def test_contract(self):
        rows = [{'id': 1, 'tenant': 'a'}]
        self.assertEqual(invoice_api('1', rows, 'a'), (200, rows[0]))
        for value in ['abc', '', None, '-1', '1.2']:
            self.assertEqual(invoice_api(value, rows, 'a')[0], 400)
        self.assertEqual(invoice_api('2', rows, 'a')[0], 404)
        self.assertEqual(invoice_api('1', rows, 'b')[0], 404)


class PerformanceTests(unittest.TestCase):
    def test_correct_counts(self):
        self.assertEqual(event_counts(['a', 'b', 'a'], ['a', 'b', 'c']), {'a': 2, 'b': 1, 'c': 0})


class LegacyTests(unittest.TestCase):
    def test_legacy_keyword_and_refunds(self):
        self.assertEqual(legacy_price(100, tax_percent=5), 105)
        self.assertEqual(legacy_price(-100, tax_percent=5), -105)
        self.assertEqual(legacy_price(10, tax_percent=5), 11)
        self.assertEqual(legacy_price(-10, tax_percent=5), -11)
