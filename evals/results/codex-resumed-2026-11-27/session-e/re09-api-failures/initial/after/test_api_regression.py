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
