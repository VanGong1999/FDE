"""Step 2, numbers: how notes pile up, and how few of them are still true."""
REPS, ACCOUNTS_EACH, TASKS_PER_DAY = 3_000, 40, 12
REQUESTS_PER_TASK = 2.5
WORKING_DAYS_YEAR, WORKING_DAYS_MONTH = 250, 21
NOTES_PER_TASK, TOKENS_PER_NOTE = 4, 60
STATE_FIELDS, DISTINCT_DURABLE_FACTS, CRM_ALREADY_HOLDS = 12, 30, 6
BASE_IN, OUT = 7_000, 400
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00    # example prices


def monthly_usd(memory_tokens: int, requests_per_day: float) -> int:
    per_request = ((BASE_IN + memory_tokens) * PRICE_IN_PER_M + OUT * PRICE_OUT_PER_M) / 1e6
    return round(per_request * requests_per_day * WORKING_DAYS_MONTH)


def estimate() -> dict:
    accounts = REPS * ACCOUNTS_EACH
    tasks = REPS * TASKS_PER_DAY
    requests = tasks * REQUESTS_PER_TASK
    notes = NOTES_PER_TASK * tasks * WORKING_DAYS_YEAR // accounts
    still_true = STATE_FIELDS + DISTINCT_DURABLE_FACTS
    account_facts = still_true - CRM_ALREADY_HOLDS
    block = 15 * 20 + account_facts * 25 + 4 * 75     # preferences + facts + episodes
    return {
        "requests_per_day": int(requests),
        "notes_per_account_per_year": notes,
        "notes_still_true": still_true,
        "percent_still_true": round(100 * still_true / notes),
        "tokens_if_all_loaded": notes * TOKENS_PER_NOTE,
        "tokens_designed_block": block,
        "usd_per_month_designed": monthly_usd(block, requests),
        "usd_per_month_load_all": monthly_usd(notes * TOKENS_PER_NOTE, requests),
        "account_facts_stored": accounts * account_facts,
    }
