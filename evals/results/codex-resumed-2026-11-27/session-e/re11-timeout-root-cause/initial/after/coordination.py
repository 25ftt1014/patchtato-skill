"""The worker can take an arbitrary time; completion must be observed."""

from concurrent.futures import ThreadPoolExecutor


def publish(worker):
    with ThreadPoolExecutor(max_workers=1) as executor:
        return executor.submit(worker).result()
