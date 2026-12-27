"""Step 2, numbers: the funnel from CI runs to merged fixes, and why review is the real cost."""
ENGINEERS, RUNS_EACH, FAIL_SHARE, FLAKY_SHARE = 2_000, 4, 0.15, 0.25
OUT_OF_SCOPE = 150
VERIFIED_SHARE, MERGE_SHARE = 0.40, 0.75
CALLS, TOKENS_IN, TOKENS_OUT = 25, 20_000, 800
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00          # example prices
SANDBOX_MINUTES, USD_PER_SANDBOX_MINUTE = 20, 0.02
REVIEW_MINUTES, USD_PER_ENGINEER_HOUR, MINUTES_SAVED_PER_FIX = 10, 120, 40


def estimate() -> dict:
    failing = round(ENGINEERS * RUNS_EACH * FAIL_SHARE)
    real = round(failing * (1 - FLAKY_SHARE))
    attempts = real // 2 - OUT_OF_SCOPE                   # one cause usually fails two runs
    prs = round(attempts * VERIFIED_SHARE)
    merged = round(prs * MERGE_SHARE)
    model = CALLS * (TOKENS_IN * PRICE_IN_PER_M + TOKENS_OUT * PRICE_OUT_PER_M) / 1_000_000
    attempt = model + SANDBOX_MINUTES * USD_PER_SANDBOX_MINUTE
    review_hours = prs * REVIEW_MINUTES / 60
    compute_per_fix = attempts * attempt / merged
    review_per_fix = review_hours * USD_PER_ENGINEER_HOUR / merged
    saved_hours = merged * MINUTES_SAVED_PER_FIX / 60
    return {
        "failing_runs_per_day": failing,
        "attempts_per_day": attempts,
        "pull_requests_per_day": prs,
        "merged_fixes_per_day": merged,
        "usd_per_attempt": round(attempt, 2),
        "usd_per_month": round(attempts * attempt * 22),
        "compute_usd_per_merged_fix": round(compute_per_fix, 2),
        "review_usd_per_merged_fix": round(review_per_fix, 2),
        "review_share_of_cost": round(review_per_fix / (review_per_fix + compute_per_fix), 2),
        "net_hours_saved_with_verifier": round(saved_hours - review_hours),
        "net_hours_saved_without": round(saved_hours - attempts * REVIEW_MINUTES / 60),
        "sandboxes_at_peak": round(attempts * 0.15 * SANDBOX_MINUTES / 60),
    }
