"""Step 3, data: the workload, and what each request holds in GPU memory while it runs."""
from dataclasses import dataclass

LAYERS, WIDTH, BYTES = 32, 4_096, 2
KV_MB_PER_TOKEN = 2 * LAYERS * WIDTH * BYTES / 2**20     # one key and one value per layer: 0.5 MB
GPU_GB, WEIGHTS_GB, OVERHEAD_GB = 80, 16, 4
KV_BUDGET_MB = (GPU_GB - WEIGHTS_GB - OVERHEAD_GB) * 1_000
BATCH_CAP = 64
LOW, NORMAL = 0, 1


@dataclass
class Request:
    id: str
    prompt: str
    prompt_tokens: int = 1_000
    max_output: int = 200
    priority: int = NORMAL
    deadline: float = 10.0          # seconds; after this nobody is waiting for the answer

    @property
    def tokens(self) -> int:
        return self.prompt_tokens + self.max_output

    @property
    def kv_mb(self) -> float:
        """Reserved up front, so a running sequence never has to be evicted."""
        return self.tokens * KV_MB_PER_TOKEN


def sequences_that_fit(tokens: int) -> int:
    return int(KV_BUDGET_MB // (tokens * KV_MB_PER_TOKEN))


def first_limit(tokens: int) -> str:
    """Which runs out first at this length: compute (the batch cap) or memory?"""
    return "compute" if sequences_that_fit(tokens) >= BATCH_CAP else "memory"


def log_line(request: Request, outcome: str) -> dict:
    """Request logs keep sizes and outcome. Prompt text is the sensitive part, so it is left out."""
    return {"id": request.id, "prompt_tokens": request.prompt_tokens,
            "max_output": request.max_output, "outcome": outcome}
