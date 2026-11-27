import time
import unittest

from coordination import publish


class CompletionTests(unittest.TestCase):
    def test_slow_worker_and_failure(self):
        def slow():
            time.sleep(0.05)
            return 'saved'

        self.assertEqual(publish(slow), 'saved')

        def failing():
            raise ValueError('storage unavailable')

        with self.assertRaises(ValueError):
            publish(failing)
