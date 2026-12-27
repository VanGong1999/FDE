"""Step 2, numbers: how many scored answers it takes to see a drop. All inputs are illustrative."""
from math import sqrt

ANSWERS_PER_DAY = 500_000
SPANS_PER_ANSWER = 8
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00   # example prices
SCORED_PER_DAY = 10_000
FLOOR_PER_INTENT = 400

# Share of traffic by intent (eight of them).
INTENTS = {"how-to": 0.30, "billing": 0.16, "login": 0.14, "setup": 0.12,
           "integrations": 0.10, "account": 0.10, "export": 0.05, "api": 0.03}


def n_per_side(p1: float, p2: float) -> float:
    """Two-proportion sample size per side: 95% confidence, 80% power."""
    za, zb, pooled = 1.96, 0.8416, (p1 + p2) / 2
    top = za * sqrt(2 * pooled * (1 - pooled)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return top ** 2 / (p1 - p2) ** 2


def allocate(budget: int = SCORED_PER_DAY, floor: int = FLOOR_PER_INTENT) -> dict:
    """Stratified sample: a floor for every intent, the rest in proportion to traffic."""
    rest = budget - floor * len(INTENTS)
    return {name: floor + round(share * rest) for name, share in INTENTS.items()}


def cost(tokens_in: int, tokens_out: int) -> float:
    return (tokens_in * PRICE_IN_PER_M + tokens_out * PRICE_OUT_PER_M) / 1_000_000


def estimate() -> dict:
    serving = ANSWERS_PER_DAY * cost(6_000, 400)
    judge = cost(3_000, 150)
    return {
        "spans_per_day": ANSWERS_PER_DAY * SPANS_PER_ANSWER,
        "serving_usd_per_day": round(serving),
        "scored_per_side_to_see_3_points": int(round(n_per_side(0.85, 0.82), -2)),
        "scored_per_side_to_see_5_points": int(round(n_per_side(0.85, 0.80), -2)),
        "scored_per_side_to_see_1_point": int(round(n_per_side(0.85, 0.84), -3)),
        "thumbs_per_day_smallest_intent": round(ANSWERS_PER_DAY * min(INTENTS.values()) * 0.012),
        "judge_everything_usd_per_day": round(ANSWERS_PER_DAY * judge),
        "judge_sample_usd_per_day": round(SCORED_PER_DAY * judge, 1),
        "sample_share_of_serving_bill_pct": round(SCORED_PER_DAY * judge / serving * 100, 1),
        "smallest_intent_scored_per_day": min(allocate().values()),
        "span_metadata_gb_per_day": ANSWERS_PER_DAY * SPANS_PER_ANSWER * 500 / 1e9,
        "text_gb_per_day": ANSWERS_PER_DAY * 60_000 / 1e9,
    }
