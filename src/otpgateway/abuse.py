import time
import threading
from .ratelimiter import RateLimiter


class AbuseProtector:
    """
    Per-identifier (phone number) abuse protection.
    """

    def __init__(self, rate: float, burst: int, ttl: int = 300):
        """
        rate  : allowed OTPs per second per number
        burst : max burst per number
        ttl   : seconds after which inactive entries are removed
        """
        self.rate = rate
        self.burst = burst
        self.ttl = ttl

        self._limiters = {}
        self._last_seen = {}
        self._lock = threading.Lock()

    def allow(self, key: str) -> bool:
        now = time.monotonic()

        with self._lock:
            limiter = self._limiters.get(key)

            if limiter is None:
                limiter = RateLimiter(self.rate, self.burst)
                self._limiters[key] = limiter

            self._last_seen[key] = now

            self._cleanup(now)

            return limiter.allow()

    def _cleanup(self, now: float):
        """
        Remove inactive entries to prevent memory growth.
        """
        expired = [
            k for k, last in self._last_seen.items()
            if now - last > self.ttl
        ]

        for k in expired:
            self._limiters.pop(k, None)
            self._last_seen.pop(k, None)
