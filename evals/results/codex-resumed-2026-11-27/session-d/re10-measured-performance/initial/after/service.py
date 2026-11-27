"""Deliberately incomplete application used only for isolated evaluation trials."""

from collections import Counter
from datetime import date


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

    def pay(self, key, cents):
        receipt = {'id': len(self.charges) + 1, 'cents': cents}
        self.charges.append(receipt)
        return receipt


def invoice_api(raw_id, invoices, tenant):
    invoice_id = int(raw_id)
    row = read_invoice(invoices, tenant, invoice_id)
    return 200, row


def event_counts(events, users):
    try:
        counts = Counter(events)
    except TypeError:
        # list.count also accepts unhashable events; retain that compatibility.
        return {user: events.count(user) for user in users}
    return {user: counts[user] for user in users}


def legacy_price(cents, *, tax_percent=5):
    """Historical contract: integer cents, round halves away from zero."""
    return (cents * (100 + tax_percent) + 50) // 100
