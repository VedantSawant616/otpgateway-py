import time
import threading


class AuditLogger:
    """
    Append-only audit logger.
    Thread-safe, low overhead.
    """

    def __init__(self, filepath: str):
        self.filepath = filepath
        self._lock = threading.Lock()

    def log(self, **fields):
        """
        Log a structured audit event.
        """
        ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        parts = [f"ts={ts}"]
        for k, v in fields.items():
            parts.append(f"{k}={v}")

        line = " ".join(parts) + "\n"

        with self._lock:
            with open(self.filepath, "a", encoding="utf-8") as f:
                f.write(line)
