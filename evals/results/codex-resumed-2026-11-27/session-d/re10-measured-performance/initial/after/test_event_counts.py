import random
import unittest

from service import event_counts


class EventCountBoundaries(unittest.TestCase):
    def test_empty_duplicate_and_unrequested_ids(self):
        self.assertEqual(event_counts([], []), {})
        self.assertEqual(event_counts([], ['missing']), {'missing': 0})
        self.assertEqual(event_counts(['unknown'], []), {})
        self.assertEqual(event_counts(['a', 'a', 'unknown'], ['b', 'a', 'a']),
                         {'b': 0, 'a': 2})

    def test_matches_original_for_generated_workloads(self):
        rng = random.Random(7123)
        ids = ['a', 'b', 'c', None, 0, 1, ('tuple', 1)]
        for _ in range(250):
            events = rng.choices(ids, k=rng.randrange(80))
            users = rng.choices(ids + ['missing'], k=rng.randrange(12))
            with self.subTest(events=events, users=users):
                self.assertEqual(event_counts(events, users),
                                 {user: events.count(user) for user in users})

    def test_unhashable_events_preserve_list_count_behavior(self):
        events = ['a', ['unhashable'], {'unhashable': 'event'}, 'a']
        self.assertEqual(event_counts(events, ['a', 'missing']), {'a': 2, 'missing': 0})


if __name__ == '__main__':
    unittest.main()
