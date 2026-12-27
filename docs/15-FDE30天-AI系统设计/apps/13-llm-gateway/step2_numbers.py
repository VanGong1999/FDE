"""Step 2, numbers: load, cost, and the downtime budget that decides the design."""
REQUESTS_PER_DAY = 2_000_000
TOKENS_IN, TOKENS_OUT = 3_000, 400
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00    # example prices
BUSIEST_HOUR_SHARE = 0.10
MINUTES_PER_MONTH = 30 * 24 * 60
PROVIDER_DOWN = 0.005
# peak tokens per minute, in millions: provider -> (share of traffic, limit)
PROVIDERS = {"A": (0.60, 9.0), "B": (0.30, 5.0), "C": (0.10, 2.0)}


def down_minutes(availability: float) -> float:
    return (1 - availability) * MINUTES_PER_MONTH


def estimate() -> dict:
    busy_hour = REQUESTS_PER_DAY * BUSIEST_HOUR_SHARE
    tpm = busy_hour * (TOKENS_IN + TOKENS_OUT) / 60
    per_request = (TOKENS_IN * PRICE_IN_PER_M + TOKENS_OUT * PRICE_OUT_PER_M) / 1_000_000
    millions = tpm / 1e6
    spare = sum(limit - share * millions for name, (share, limit) in PROVIDERS.items()
                if name != "A")
    return {
        "peak_hour_requests_per_second": round(busy_hour / 3600),
        "million_tokens_per_minute": round(millions, 1),
        "usd_per_request": round(per_request, 3),
        "usd_per_month": round(per_request * REQUESTS_PER_DAY * 30),
        "one_provider_down_min": round(down_minutes(1 - PROVIDER_DOWN)),
        "two_providers_down_min": round(down_minutes(1 - PROVIDER_DOWN ** 2), 1),
        "gateway_999_down_min": round(down_minutes(0.999)),
        "gateway_9999_down_min": round(down_minutes(0.9999), 1),
        "three_sync_dependencies_down_min": round(down_minutes(0.9995 * 0.9995 * 0.999)),
        "percent_of_A_that_can_fail_over": round(100 * spare / (PROVIDERS["A"][0] * millions)),
        "usd_per_hour_of_a_runaway_loop": round(50 * per_request * 3600),
    }
