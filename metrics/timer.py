"""Context manager and decorator for timing code blocks."""

import functools
import time

from .window import LatencyRecorder


class Timer:
    def __init__(self, recorder: LatencyRecorder):
        self.recorder = recorder
        self._start = 0.0

    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, *exc):
        self.recorder.observe(time.perf_counter() - self._start)
        return False


def timed(recorder: LatencyRecorder):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            with Timer(recorder):
                return fn(*args, **kwargs)
        return wrapper
    return decorator
