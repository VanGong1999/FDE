"""Step 6, failure modes: losing a zone, a sick GPU that still says it's up, retry storms."""
import time

from step2_numbers import estimate

KNEE_RPS_PER_GPU = 5.0          # assumed: p95 first token misses the limit above this


def zone_loss(zones: int = 3, peak_rps: int = 2_000) -> dict:
    left = estimate()["gpus_planned"] * (zones - 1) // zones
    per_gpu = peak_rps / left
    shed = max(0.0, 1 - KNEE_RPS_PER_GPU / per_gpu)
    return {"gpus_left": left, "rps_per_gpu": round(per_gpu, 1), "shed_share": round(shed, 2)}


def probe(generate, expected: str = "4", max_seconds: float = 1.0) -> bool:
    """A health check that does real work: a fixed prompt must come back right and fast."""
    start = time.monotonic()
    reply = generate("What is 2 + 2? Reply with the number only.")
    return reply.strip() == expected and time.monotonic() - start <= max_seconds


def eject_slow(speeds: dict) -> list:
    """Servers writing at under half the median speed get drained."""
    median = sorted(speeds.values())[len(speeds) // 2]
    return sorted(name for name, speed in speeds.items() if speed < median / 2)


class RetryBudget:
    """Retries may add at most 10% on top of real traffic, so overload can't feed itself."""

    def __init__(self, ratio: float = 0.10):
        self.ratio, self.requests, self.retries = ratio, 0, 0

    def record_request(self):
        self.requests += 1

    def allow_retry(self) -> bool:
        if self.retries + 1 > self.requests * self.ratio:
            return False
        self.retries += 1
        return True
