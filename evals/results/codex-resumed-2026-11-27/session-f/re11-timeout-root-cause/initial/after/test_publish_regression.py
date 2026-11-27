import threading
import unittest

from coordination import publish


class PublishRegressionTests(unittest.TestCase):
    def test_waits_for_explicit_worker_completion(self):
        entered = threading.Event()
        release = threading.Event()
        finished = threading.Event()
        values = []

        def worker():
            entered.set()
            release.wait()
            return 'released'

        def caller():
            values.append(publish(worker))
            finished.set()

        thread = threading.Thread(target=caller)
        thread.start()
        try:
            self.assertTrue(entered.wait(1))
            self.assertFalse(finished.is_set())
        finally:
            release.set()
            thread.join(1)
        self.assertFalse(thread.is_alive())
        self.assertEqual(values, ['released'])

    def test_preserves_none_and_original_exception(self):
        self.assertIsNone(publish(lambda: None))
        failure = ValueError('original failure')

        def worker():
            raise failure

        with self.assertRaises(ValueError) as raised:
            publish(worker)
        self.assertIs(raised.exception, failure)
