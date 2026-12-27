"""Step 2, numbers: why the agent cannot be handed the whole tool catalogue."""
SERVICES, OPERATIONS_EACH = 5_000, 6
TOKENS_PER_DEFINITION = 500
CONTEXT_WINDOW = 200_000
PRICE_IN_PER_M = 3.00                      # example price
USERS, TASKS_EACH, CALLS_PER_TASK = 10_000, 6, 5
BUSIEST_HOUR_SHARE = 0.15
META_TOOLS, META_TOOL_TOKENS = 3, 200      # search, fetch schema, call
SEARCH_RESULTS, RESULT_TOKENS, SCHEMAS_FETCHED = 5, 40, 2
RAW_REPLY, TRIMMED_REPLY = 6_000, 500
WORKING_DAYS = 22
ENTITLED_OPERATIONS = 600


def estimate() -> dict:
    tools = SERVICES * OPERATIONS_EACH
    catalogue = tools * TOKENS_PER_DEFINITION
    search_then_fetch = (META_TOOLS * META_TOOL_TOKENS + SEARCH_RESULTS * RESULT_TOKENS
                         + SCHEMAS_FETCHED * TOKENS_PER_DEFINITION)
    tasks = USERS * TASKS_EACH
    calls = tasks * CALLS_PER_TASK
    # five replies per task are trimmed, each saving the difference
    saved_per_task = (RAW_REPLY - TRIMMED_REPLY) * CALLS_PER_TASK
    saved_usd_per_day = tasks * saved_per_task * PRICE_IN_PER_M / 1_000_000
    return {
        "tools": tools,
        "catalogue_tokens": catalogue,
        "context_windows_needed": catalogue // CONTEXT_WINDOW,
        "definitions_per_window": CONTEXT_WINDOW // TOKENS_PER_DEFINITION,
        "usd_per_call_if_loaded": round(catalogue * PRICE_IN_PER_M / 1_000_000, 2),
        "search_then_fetch_tokens": search_then_fetch,
        "times_smaller": round(catalogue / search_then_fetch),
        "tool_calls_per_day": calls,
        "peak_calls_per_second": round(calls * BUSIEST_HOUR_SHARE / 3600, 1),
        "tokens_saved_per_task": saved_per_task,
        "usd_saved_per_month": round(saved_usd_per_day * WORKING_DAYS),
        "percent_a_user_may_call": round(100 * ENTITLED_OPERATIONS / tools),
    }
