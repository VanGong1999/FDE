"""Step 2, numbers: refunds per tier against what reviewers can approve well."""
ORDERS_PER_DAY, REFUND_PERCENT = 100_000, 6
# name: (percent of refunds, average dollars)
SIZES = {"up_to_100": (70, 40), "100_to_500": (20, 220),
         "500_to_2000": (8, 900), "2000_to_5000": (2, 3_000)}
REVIEWERS, MINUTES_PER_REVIEW, FOCUS_HOURS = 12, 5, 5
SAMPLE_PERCENT = 5


def estimate() -> dict:
    refunds = ORDERS_PER_DAY * REFUND_PERCENT // 100
    count = {k: refunds * share // 100 for k, (share, _) in SIZES.items()}
    dollars = sum(count[k] * average for k, (_, average) in SIZES.items())
    capacity = REVIEWERS * (FOCUS_HOURS * 60 // MINUTES_PER_REVIEW)
    top = count["2000_to_5000"]                          # needs two approvals each
    review_everything_over_100 = count["100_to_500"] + count["500_to_2000"] + 2 * top
    goods_back = count["500_to_2000"] // 2               # evidence moves these to the hold
    hold = count["100_to_500"] + goods_back
    designed = (count["500_to_2000"] - goods_back) + 2 * top + hold * SAMPLE_PERCENT // 100
    return {
        "refunds_per_day": refunds,
        "usd_refunded_per_day": dollars,
        "approvals_team_can_do": capacity,
        "approvals_if_all_over_100": review_everything_over_100,
        "held_per_day": hold,
        "approvals_designed": designed,
        "percent_of_capacity": round(100 * designed / capacity),
    }
