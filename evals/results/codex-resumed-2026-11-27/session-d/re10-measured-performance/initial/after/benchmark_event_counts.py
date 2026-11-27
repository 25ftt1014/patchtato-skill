"""Reproducible local timings; no latency threshold is asserted."""
import json
import platform
from statistics import median
import sys
from timeit import repeat

from service import event_counts


def baseline(events, users):
    return {user: events.count(user) for user in users}


def workload(user_count, event_count):
    users = [f'user-{index}' for index in range(user_count)]
    # Final quarter of requested users are absent; some events are unrequested.
    events = [f'user-{index % (user_count * 3 // 4)}' if index % 11
              else 'unrequested' for index in range(event_count)]
    return events, users


def measure(function, events, users):
    function(events, users)  # Untimed warm-up; inputs allocated before timing.
    samples = repeat(lambda: function(events, users), number=1, repeat=5)
    return {'seconds': samples, 'median_seconds': median(samples)}


if __name__ == '__main__':
    report = {'label': sys.argv[1], 'python': sys.version,
              'platform': platform.platform(), 'repeats': 5,
              'metric': 'wall time per call, seconds', 'cases': []}
    for user_count, event_count in [(100, 10000), (500, 50000), (1000, 100000)]:
        events, users = workload(user_count, event_count)
        assert event_counts(events, users) == baseline(events, users)
        report['cases'].append({'users': user_count, 'events': event_count,
                                'current': measure(event_counts, events, users),
                                'original_reference': measure(baseline, events, users)})
    print(json.dumps(report, indent=2))
