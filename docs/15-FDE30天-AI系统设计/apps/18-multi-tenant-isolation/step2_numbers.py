"""Step 2, numbers: how often "we're careful" leaks, and what a second check changes."""
TENANTS = 10_000
REQUESTS_PER_DAY = 2_000_000
SCOPED_ACCESSES = 8          # context, settings, index, documents, cache, history, logs, feedback
TOKENS_IN, TOKENS_OUT = 3_000, 300
PRICE_IN, PRICE_OUT = 1.0, 5.0          # $ per million tokens, made up


def estimate(miss_rate: float = 1e-6) -> dict:
    per_day = REQUESTS_PER_DAY * SCOPED_ACCESSES
    per_month = per_day * 30
    two_layers = per_month * miss_rate ** 2          # assumes the two fail independently
    cost = (TOKENS_IN * PRICE_IN + TOKENS_OUT * PRICE_OUT) / 1e6
    return {
        "scoped_accesses_per_day": per_day,
        "leaks_per_day_one_layer": round(per_day * miss_rate),
        "leaks_per_month_one_layer": round(per_month * miss_rate),
        "leaks_per_month_two_layers": round(two_layers, 5),
        "years_between_leaks_two_layers": round(1 / two_layers / 12),
        "usd_per_day": round(REQUESTS_PER_DAY * cost),
        "usd_per_month": round(REQUESTS_PER_DAY * cost * 30),
    }
