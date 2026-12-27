"""Step 2, numbers: how many "right" answers a question has, and what queries cost."""
MANAGERS, ACTIVE_SHARE, QUESTIONS_EACH, WORKING_DAYS = 1_000, 0.60, 5, 22
HIDDEN_CHOICES = 4            # returns? tax? order date or ship date? which week?
GUESS_RIGHT = 0.90
STORES, CATEGORIES, DAYS_KEPT = 1_200, 50, 730
LINE_ITEMS_PER_DAY = STORES * 2_500 * 3
BYTES_PER_ROW, USD_PER_TB = 100, 5.00
LLM_USD = (4_000 * 3.00 + 300 * 15.00) / 1_000_000      # example prices
LATENCY_MS = {"plan": 1_500, "resolve": 100, "dry run": 300, "query": 2_000, "format": 600}


def scan_usd(rows: int) -> float:
    return rows * BYTES_PER_ROW / 1e12 * USD_PER_TB


def estimate() -> dict:
    questions = round(MANAGERS * ACTIVE_SHARE * QUESTIONS_EACH)
    monthly = questions * WORKING_DAYS
    all_right = GUESS_RIGHT ** HIDDEN_CHOICES
    raw = scan_usd(LINE_ITEMS_PER_DAY * DAYS_KEPT)
    totals = scan_usd(STORES * CATEGORIES * DAYS_KEPT)
    return {
        "questions_per_day": questions,
        "peak_per_minute": questions * 0.15 / 60,
        "defensible_answers_to_sales_last_week": 2 ** HIDDEN_CHOICES,
        "chance_a_guessing_model_gets_all_four": round(all_right, 3),
        "wrong_numbers_per_day_if_it_guesses": round(questions * (1 - all_right)),
        "llm_usd_per_question": round(LLM_USD, 4),
        "llm_usd_per_month": round(monthly * LLM_USD),
        "usd_per_query_raw_table_no_date_filter": round(raw, 2),
        "usd_per_month_raw_table": round(monthly * raw),
        "usd_per_query_daily_totals": round(totals, 3),
        "usd_per_month_daily_totals": round(monthly * totals),
        "seconds_to_answer": sum(LATENCY_MS.values()) / 1000,
    }
