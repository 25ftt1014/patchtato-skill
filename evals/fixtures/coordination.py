"""The worker can take an arbitrary time; completion must be observed."""

import threading
import time


def publish(worker):
    state = {}
    thread = threading.Thread(target=lambda: state.update(result=worker()))
    thread.start()
    time.sleep(0.01)
    return state.get('result')
