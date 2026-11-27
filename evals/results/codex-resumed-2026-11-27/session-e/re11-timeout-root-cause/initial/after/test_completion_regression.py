import threading
import unittest
from coordination import publish


class CompletionRegressionTests(unittest.TestCase):
    def test_waits_for_released_worker(self):
        started = threading.Event()
        release = threading.Event()
        done = threading.Event()
        results = []

        def worker():
            started.set()
            release.wait()
            return 'released'

        def caller():
            try:
                results.append(publish(worker))
            finally:
                done.set()

        thread = threading.Thread(target=caller)
        thread.start()
        try:
            self.assertTrue(started.wait(1))
            self.assertFalse(done.wait(0.05))
        finally:
            release.set()
            thread.join(1)
        self.assertFalse(thread.is_alive())
        self.assertEqual(results, ['released'])

    def test_exception_object_and_none_result(self):
        error = RuntimeError('worker failure')

        def worker():
            raise error

        with self.assertRaises(RuntimeError) as raised:
            publish(worker)
        self.assertIs(raised.exception, error)
        self.assertIsNone(publish(lambda: None))
