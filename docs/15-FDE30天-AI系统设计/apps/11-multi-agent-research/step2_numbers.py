"""Step 2, numbers: reading time decides the design; tokens decide when not to split."""
SOURCES, MINUTES_PER_SOURCE = 120, 0.5
PLAN, WRITE, CHECK = 1, 3, 2                  # minutes that do not divide
LIMIT_MINUTES, AGENTS = 20, 6
STARTUP_TOKENS, TOKENS_PER_SOURCE = 50_000, 15_000
OTHER_IN, OUT = 107_000, 88_500               # plan, writer, checker; all output
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00    # example prices
BRIEFS_PER_MONTH = 550


def run_minutes(agents: int) -> float:
    return PLAN + SOURCES / agents * MINUTES_PER_SOURCE + WRITE + CHECK


def input_tokens(agents: int) -> int:
    return agents * STARTUP_TOKENS + SOURCES * TOKENS_PER_SOURCE + OTHER_IN


def estimate() -> dict:
    tokens_in = input_tokens(AGENTS)
    per_brief = (tokens_in * PRICE_IN_PER_M + OUT * PRICE_OUT_PER_M) / 1_000_000
    reading_time = LIMIT_MINUTES - PLAN - WRITE - CHECK - 3     # keep 3 minutes spare
    one_agent_reads = int(reading_time / MINUTES_PER_SOURCE)
    return {
        "minutes_one_agent": run_minutes(1),
        "sources_one_agent_reads_in_time": one_agent_reads,
        "percent_of_sources": round(100 * one_agent_reads / SOURCES),
        "minutes_six_agents": run_minutes(AGENTS),
        "minutes_twenty_agents": run_minutes(20),
        "input_tokens_per_brief": tokens_in,
        "usd_per_brief": round(per_brief, 2),
        "usd_per_month": round(per_brief * BRIEFS_PER_MONTH),
        # a narrow question: every agent pays start-up and reads the same 3 sources
        "tokens_small_question_one_agent": STARTUP_TOKENS + 3 * TOKENS_PER_SOURCE,
        "tokens_small_question_six_agents": AGENTS * (STARTUP_TOKENS + 3 * TOKENS_PER_SOURCE),
        "wrong_citations_per_brief_at_97pct": round(90 * 0.03, 1),
    }


def should_split(sources: int, parts_are_independent: bool) -> bool:
    too_slow = PLAN + sources * MINUTES_PER_SOURCE + WRITE + CHECK > LIMIT_MINUTES
    return too_slow and parts_are_independent
