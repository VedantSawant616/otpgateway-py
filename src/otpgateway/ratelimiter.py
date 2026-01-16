import time
import threading


class RateLimiter:
    """
    Token Bucket rate limiter.
    Allows `rate` events per second with burst capacity.
    """

    def __init__(self, rate: float, capacity: int):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last_refill = time.monotonic()
        self.lock = threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()
            elapsed = now - self.last_refill

            refill = elapsed * self.rate
            if refill > 0:
                self.tokens = min(self.capacity, self.tokens + refill)
                self.last_refill = now

            if self.tokens >= 1:
                self.tokens -= 1
                return True

            return False
