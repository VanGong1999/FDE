"""Step 2, numbers: cost is small; the count of hijacked runs is what decides. Illustrative inputs."""
USERS, EMAILS_PER_DAY, EXTERNAL_SHARE, WORKDAYS = 10_000, 120, 0.25, 250
HOSTILE_SHARE = 1 / 1_000      # of outside mail, after the spam filter
FOOLED_RATE = 1 / 1_000        # a hostile email that gets the model to obey it


def chance_of_at_least_one(rate: float, attempts: float) -> float:
    return 1 - (1 - rate) ** attempts


def estimate() -> dict:
    reads = USERS * EMAILS_PER_DAY
    reader = (1_000 * 0.30 + 100 * 1.50) / 1e6      # small model
    drafter = (5_000 * 3 + 300 * 15) / 1e6          # mid model
    per_day = reads * reader + USERS * 8 * drafter
    hostile = USERS * EMAILS_PER_DAY * EXTERNAL_SHARE * WORKDAYS * HOSTILE_SHARE
    return {
        "emails_read_per_day": reads,
        "usd_per_month": round(per_day * 21),
        "usd_per_user_month": round(per_day * 21 / USERS, 2),
        "hostile_emails_per_year": round(hostile),
        "hijacked_runs_per_year": round(hostile * FOOLED_RATE),
        "hijacked_runs_if_100x_better": round(hostile / 100_000, 2),
        "chance_of_one_if_100x_better_pct": round(chance_of_at_least_one(1 / 100_000, hostile) * 100, 1),
        "targeted_person_200_emails_pct": round(chance_of_at_least_one(FOOLED_RATE, 200) * 100),
        "strong_confirmations_per_user_day": round(6 * 0.10, 1),
    }
