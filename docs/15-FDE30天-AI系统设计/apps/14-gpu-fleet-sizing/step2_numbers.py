"""Step 2, numbers: requests -> tokens -> GPU-seconds -> GPUs. Every input is made up."""
import math

from step1_clarify import REQUIREMENTS as R

PREFILL_TOK_S = 20_000          # assumed: reading the prompt
DECODE_TOK_S = 2_000            # assumed: writing, at a batch of 64
PLANNED_LOAD = 0.60             # share of flat out, leaves room so new requests don't wait
USD_PER_GPU_HOUR = 2.0
HOURS_PER_MONTH = 730
AVERAGE_GPUS = 300              # with autoscaling
AVERAGE_RPS = 1_000
API_USD_PER_M_TOKENS = 0.40


def step_ms(batch: int) -> float:
    """Assumed decode step time from a load test."""
    return 16 + batch / 4


def tokens_per_second(batch: int) -> tuple:
    """(per stream, whole GPU). A bigger batch raises the total and slows each reader."""
    per_stream = 1000 / step_ms(batch)
    return per_stream, per_stream * batch


def gpu_seconds(prompt=R.prompt_tokens, output=R.output_tokens, cached=0, speed=1.0) -> float:
    return ((prompt - cached) / PREFILL_TOK_S + output / DECODE_TOK_S) / speed


def gpus_needed(rps=R.peak_rps, load=PLANNED_LOAD, **request) -> int:
    flat_out = 1 / gpu_seconds(**request)
    return math.ceil(round(rps / (flat_out * load), 6))


def estimate() -> dict:
    planned = gpus_needed()
    tokens_month = AVERAGE_RPS * (R.prompt_tokens + R.output_tokens) * HOURS_PER_MONTH * 3600
    autoscaled = AVERAGE_GPUS * USD_PER_GPU_HOUR * HOURS_PER_MONTH
    return {
        "prompt_tokens_per_s": R.peak_rps * R.prompt_tokens,
        "output_tokens_per_s": R.peak_rps * R.output_tokens,
        "gpus_naive_output_only": math.ceil(R.peak_rps / (DECODE_TOK_S / R.output_tokens)),
        "gpu_seconds_per_request": round(gpu_seconds(), 3),
        "gpus_flat_out": gpus_needed(load=1.0),
        "planned_rps_per_gpu": round(R.peak_rps / planned, 1),
        "gpus_planned": planned,
        "nodes_of_8": math.ceil(planned / 8),
        "usd_per_month_fixed": round(planned * USD_PER_GPU_HOUR * HOURS_PER_MONTH),
        "usd_per_month_autoscaled": round(autoscaled),
        "usd_per_m_tokens": round(autoscaled / (tokens_month / 1e6), 2),
        "api_usd_per_month": int(round(tokens_month / 1e6 * API_USD_PER_M_TOKENS, -4)),
    }


def sensitivity() -> dict:
    """How the GPU count moves if a step 1 assumption is wrong."""
    return {
        "400 output tokens": gpus_needed(output=400),
        "4,000 prompt tokens": gpus_needed(prompt=4_000),
        "600 prompt tokens cached": gpus_needed(cached=600),
        "plan at 70% load": gpus_needed(load=0.70),
        "model runs 2x faster": gpus_needed(speed=2.0),
    }
