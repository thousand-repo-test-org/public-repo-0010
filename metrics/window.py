"""Sliding-window counters and latency percentiles."""

import bisect
import threading
import time
from collections import deque


class SlidingCounter:
    def __init__(self, window_seconds: float = 60.0):
        self.window = window_seconds
        self._events: deque[tuple[float, int]] = deque()
        self._lock = threading.Lock()

    def _evict(self, now: float) -> None:
        cutoff = now - self.window
        while self._events and self._events[0][0] < cutoff:
            self._events.popleft()

    def increment(self, amount: int = 1) -> None:
        now = time.monotonic()
        with self._lock:
            self._evict(now)
            self._events.append((now, amount))

    def count(self) -> int:
        now = time.monotonic()
        with self._lock:
            self._evict(now)
            return sum(amount for _, amount in self._events)

    def rate_per_second(self) -> float:
        return self.count() / self.window


class LatencyRecorder:
    def __init__(self, max_samples: int = 5000):
        self._samples: deque[float] = deque(maxlen=max_samples)
        self._lock = threading.Lock()

    def observe(self, seconds: float) -> None:
        with self._lock:
            self._samples.append(seconds)

    def percentile(self, p: float) -> float:
        if not 0 <= p <= 100:
            raise ValueError("p must be in [0, 100]")
        with self._lock:
            data = sorted(self._samples)
        if not data:
            return 0.0
        idx = min(int(len(data) * p / 100), len(data) - 1)
        return data[idx]

    def summary(self) -> dict[str, float]:
        return {"p50": self.percentile(50), "p95": self.percentile(95), "p99": self.percentile(99)}
