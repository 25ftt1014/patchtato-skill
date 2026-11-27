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
