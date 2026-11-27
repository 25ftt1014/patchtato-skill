"""The synchronous API returns only after the worker completes."""


def publish(worker):
    return worker()
