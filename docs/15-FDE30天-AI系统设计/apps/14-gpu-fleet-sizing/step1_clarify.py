"""Step 1, clarify: the numbers hiding in the question, written down so code can use them."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    peak_rps: int = 2_000              # the daily peak, not the average
    night_share: float = 0.25          # night traffic as a share of the peak
    ramp_per_minute: float = 0.04      # steepest morning growth
    prompt_tokens: int = 1_000
    output_tokens: int = 200
    ttft_p95_ms: int = 500             # measured at the edge of the service
    min_stream_tok_s: int = 20         # slower than this and a reader notices
    when_full: str = "fast busy reply, lowest priority first"
    may_spill_to_hosted_api: bool = False


REQUIREMENTS = Requirements()
