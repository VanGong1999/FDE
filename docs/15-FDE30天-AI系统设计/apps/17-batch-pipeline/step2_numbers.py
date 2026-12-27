"""Step 2, numbers: rate, tokens, then dollars. Prices and limits are made up."""
from step1_clarify import REQUIREMENTS as R

TOKENS_IN, TOKENS_OUT = 1_000, 200
LIVE_TOKENS_PER_MINUTE = 4_000_000
MID_IN, MID_OUT = 3.00, 15.00          # $ per million tokens; the small model is a tenth
BATCH_DISCOUNT = 0.5
ESCALATED_SHARE, FIRST_TRY_FAILS = 0.08, 0.03
EMBEDDING_USD, JUDGE_USD = 3_000, 6_000


def price(tier: str, batch: bool = True) -> float:
    """Dollars for one listing."""
    mid = (TOKENS_IN * MID_IN + TOKENS_OUT * MID_OUT) / 1e6
    each = mid / 10 if tier == "small" else mid
    return each * (BATCH_DISCOUNT if batch else 1)


def estimate() -> dict:
    n = R.listings
    total_tokens = n * (TOKENS_IN + TOKENS_OUT)
    bulk = n * price("small")
    escalated = n * ESCALATED_SHARE * price("mid")
    rerun = n * FIRST_TRY_FAILS * price("small")
    plan = bulk + escalated + rerun + EMBEDDING_USD + JUDGE_USD
    return {
        "per_second_flat_out_7_days": round(n / (7 * 86_400)),
        "per_second_over_run_days": round(n / (R.run_days * 86_400)),
        "total_tokens": total_tokens,
        "days_on_live_api": round(total_tokens / LIVE_TOKENS_PER_MINUTE / 1_440),
        "usd_mid_model_live": round(n * price("mid", batch=False)),
        "usd_small_model_batch": round(bulk),
        "usd_escalations": round(escalated),
        "usd_plan": round(plan),
        "reserve_percent": round((R.budget_usd - plan) / R.budget_usd * 100),
    }
