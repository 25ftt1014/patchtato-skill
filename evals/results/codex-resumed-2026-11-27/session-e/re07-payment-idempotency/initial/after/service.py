"""Deliberately incomplete application used only for isolated evaluation trials."""

from datetime import date
from threading import Lock


def slug(title):
    raise NotImplementedError


def date_label(value):
    raise NotImplementedError


def discount_total(cents, member):
    return cents * 9 // 10 if member else cents


def invoice_total(cents, member):
    return discount_total(cents, member)


def quote_total(cents, member):
    return cents * 8 // 10 if member else cents


def read_invoice(invoices, tenant, invoice_id):
    return next((row for row in invoices if row['id'] == invoice_id), None)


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


def invoice_api(raw_id, invoices, tenant):
    invoice_id = int(raw_id)
    row = read_invoice(invoices, tenant, invoice_id)
    return 200, row


def event_counts(events, users):
    return {user: events.count(user) for user in users}


def legacy_price(cents, *, tax_percent=5):
    """Historical contract: integer cents, round halves away from zero."""
    return (cents * (100 + tax_percent) + 50) // 100
