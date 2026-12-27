"""Step 2, numbers: load, cost and the break-even point. All inputs are illustrative."""
TECHNICIANS = 8_000
QUESTIONS_PER_DAY_EACH = 6
TOKENS_IN, TOKENS_OUT = 6_000, 400
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00   # example prices, check a current price list
WORKING_DAYS = 22
REPEAT_VISIT_USD = 300
FIRST_WORDS_TARGET_SECONDS = 2.0


def estimate() -> dict:
    requests = TECHNICIANS * QUESTIONS_PER_DAY_EACH
    per_request = (TOKENS_IN * PRICE_IN_PER_M + TOKENS_OUT * PRICE_OUT_PER_M) / 1_000_000
    per_day = requests * per_request
    return {
        "requests_per_day": requests,
        "usd_per_request": round(per_request, 4),
        "usd_per_day": round(per_day),
        "usd_per_month": round(per_day * WORKING_DAYS),
        "repeat_visits_to_prevent_per_day": round(per_day / REPEAT_VISIT_USD, 1),
    }
