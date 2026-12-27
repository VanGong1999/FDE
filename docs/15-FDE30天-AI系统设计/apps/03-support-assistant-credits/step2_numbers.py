"""Step 2, numbers: load, model cost and where the credit dollars are. All inputs are made up."""
SUBSCRIBERS, BILLING_SHARE_PER_MONTH, DAYS = 40_000_000, 0.06, 30
CALLS, TOKENS_IN_EACH, TOKENS_OUT_EACH = 4, 3_000, 200
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00     # example prices, check a current price list
HUMAN_CONTACT_USD, RESOLVED_SHARE = 6, 0.50
DISPUTE_SHARE, CREDIT_DUE_SHARE = 0.25, 0.60
# (name, share of credit cases, average dollars)
TIERS = [("up to $25", 0.80, 10), ("$25 to $100", 0.15, 50), ("over $100", 0.05, 200)]


def estimate() -> dict:
    per_day = round(SUBSCRIBERS * BILLING_SHARE_PER_MONTH / DAYS)
    per_conversation = CALLS * (TOKENS_IN_EACH * PRICE_IN_PER_M + TOKENS_OUT_EACH * PRICE_OUT_PER_M) / 1_000_000
    model_month = per_day * per_conversation * DAYS
    credits = round(per_day * DISPUTE_SHARE * CREDIT_DUE_SHARE)
    dollars = [round(credits * share) * average for _, share, average in TIERS]
    return {
        "conversations_per_day": per_day,
        "peak_per_second": round(per_day * 0.10 / 3600, 1),
        "model_usd_per_conversation": round(per_conversation, 3),
        "model_usd_per_month": round(model_month),
        "human_cost_avoided_per_day": round(per_day * RESOLVED_SHARE * HUMAN_CONTACT_USD),
        "credits_per_day": credits,
        "credit_usd_per_day": sum(dollars),
        "credit_usd_per_month": sum(dollars) * DAYS,
        "credits_vs_model_bill": round(sum(dollars) * DAYS / model_month),
        "auto_tier_share_of_cases": TIERS[0][1],
        "auto_tier_share_of_dollars": round(dollars[0] / sum(dollars), 2),
        "usd_per_day_if_1pct_of_auto_wrong": round(dollars[0] * 0.01),
        "approval_agent_hours_per_day": round(credits * TIERS[1][1] / 60),
    }
