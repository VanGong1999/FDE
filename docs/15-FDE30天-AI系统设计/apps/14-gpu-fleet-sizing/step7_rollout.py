"""Step 7, rollout: shadow real traffic, then 5, 25 and 100%, with a way back."""
STAGES = ["one node load test", "shadow", "5%", "25%", "100%"]
ROLLBACK = "route to hosted API"


def gate(ttft_p95_ms: float, hung: int, eval_score: float, api_score: float,
         noise: float = 0.01, held_through_daily_peak: bool = True) -> bool:
    return (ttft_p95_ms < 500 and hung == 0 and eval_score >= api_score - noise
            and held_through_daily_peak)


def next_step(current: str, passed: bool) -> str:
    if not passed:
        return ROLLBACK
    return STAGES[min(STAGES.index(current) + 1, len(STAGES) - 1)]
