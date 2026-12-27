"""Step 4, request path: admit by tokens, route to the least loaded server, say busy fast.

    gateway ─► router (fewest tokens in flight) ─► one model server per GPU
       │                                              ▲
       └─► "busy, retry" when nothing has room        └── autoscaler (buffer for cold start)
"""
from dataclasses import dataclass

from common.llm import ModelDown, complete
from step1_clarify import REQUIREMENTS as R
from step2_numbers import tokens_per_second
from step3_data import BATCH_CAP, KV_BUDGET_MB, LOW, Request, log_line

QUEUE_LIMIT = 8
LOW_PRIORITY_CUTOFF = 0.80      # keep the last 20% of the fleet for people who are waiting
COLD_START_MINUTES = 8          # node 4 + pull 2 + load 1.5 + health 0.5


@dataclass
class Result:
    id: str
    status: str                  # "ok", "busy" or "error"
    text: str = ""
    retry_after_s: int = 0


def offline_model(prompt):
    return f"reply to: {prompt}"


class ModelServer:
    def __init__(self, name):
        self.name, self.healthy = name, True
        self.active, self.queue = {}, []          # id -> [request, tokens still to write]

    @property
    def kv_used(self) -> float:
        return sum(r.kv_mb for r, _ in self.active.values())

    @property
    def tokens_in_flight(self) -> int:
        return sum(r.tokens for r, _ in self.active.values()) + sum(r.tokens for r in self.queue)

    def fits_now(self, request) -> bool:
        return len(self.active) < BATCH_CAP and self.kv_used + request.kv_mb <= KV_BUDGET_MB

    def accept(self, request) -> bool:
        if self.fits_now(request) and not self.queue:
            self.active[request.id] = [request, request.max_output]
        elif len(self.queue) < QUEUE_LIMIT:
            self.queue.append(request)            # bounded, so waiting can't grow forever
        else:
            return False
        return True

    def tick(self, now: float, seconds: float = 1.0) -> list:
        """Continuous batching: finished sequences leave and waiting ones join every tick."""
        done = []
        for request in [r for r in self.queue if now > r.deadline]:
            self.queue.remove(request)
            done.append(Result(request.id, "error", "deadline passed while queued"))
        while self.queue and self.fits_now(self.queue[0]):
            request = self.queue.pop(0)
            self.active[request.id] = [request, request.max_output]
        if not self.active:
            return done
        per_stream, _ = tokens_per_second(len(self.active))
        for key, entry in list(self.active.items()):
            entry[1] -= per_stream * seconds
            if entry[1] <= 0:
                del self.active[key]
                done.append(generate(entry[0]))
        return done


def generate(request: Request) -> Result:
    try:
        text = complete(request.prompt, system="Answer briefly.", offline=offline_model)
    except ModelDown as error:
        return Result(request.id, "error", str(error))
    return Result(request.id, "ok", text)


class Gateway:
    def __init__(self, servers):
        self.servers, self.logs = servers, []

    def load(self) -> float:
        up = [s for s in self.servers if s.healthy]
        return sum(len(s.active) for s in up) / (BATCH_CAP * len(up)) if up else 1.0

    def route(self, request):
        """Fewest tokens in flight, not round robin: request sizes differ by 10x or more."""
        for server in sorted((s for s in self.servers if s.healthy), key=lambda s: s.tokens_in_flight):
            if server.accept(request):
                return server
        return None

    def submit(self, request: Request):
        """Returns None if accepted, or an immediate Result if refused."""
        if request.kv_mb > KV_BUDGET_MB:
            refusal = Result(request.id, "error", "request is larger than one GPU's memory")
        elif request.priority == LOW and self.load() >= LOW_PRIORITY_CUTOFF:
            refusal = Result(request.id, "busy", retry_after_s=5)
        elif self.route(request) is None:
            refusal = Result(request.id, "busy", retry_after_s=2)
        else:
            self.logs.append(log_line(request, "accepted"))
            return None
        self.logs.append(log_line(request, refusal.status))
        return refusal

    def tick(self, now: float) -> list:
        return [result for s in self.servers if s.healthy for result in s.tick(now)]


def fleet_needed_now(rps: float, cold_start_minutes: float = COLD_START_MINUTES,
                     per_gpu_rps: float = 4.0) -> int:
    """Autoscaler target: hold enough for the traffic that arrives before a new GPU can serve."""
    return round(rps * (1 + R.ramp_per_minute) ** cold_start_minutes / per_gpu_rps)
