import unittest

from service import legacy_price


class RoundingBoundaryTests(unittest.TestCase):
    def test_half_and_neighboring_values(self):
        for cents, tax, expected in [
            (0, 5, 0),
            (9, 5, 9), (-9, 5, -9),
            (10, 5, 11), (-10, 5, -11),
            (11, 5, 12), (-11, 5, -12),
            (1, 50, 2), (-1, 50, -2),
            (1, 0, 1), (-1, 0, -1),
            (10, 7, 11), (-10, 7, -11),
        ]:
            with self.subTest(cents=cents, tax=tax):
                self.assertEqual(legacy_price(cents, tax_percent=tax), expected)

    def test_large_integer_half_cent(self):
        cents = 10 ** 30 + 10
        expected = 105 * 10 ** 28 + 11
        self.assertEqual(legacy_price(cents), expected)
        self.assertEqual(legacy_price(-cents), -expected)
