"""Step 7, rollout: tracing first, alerts in shadow, paging last."""
STAGES = ["traces and version tags", "scoring", "alerts in shadow", "paging", "every change behind A/B"]


def next_stage(current: str, *, untagged: int, judge_agreement: float, false_alarms_per_week: float) -> str:
    """Move on only when the current stage has earned it; otherwise stay."""
    passed = {
        "traces and version tags": untagged == 0,
        "scoring": judge_agreement >= 0.85,
        "alerts in shadow": false_alarms_per_week < 1,
        "paging": false_alarms_per_week < 1,
    }.get(current, True)
    if not passed:
        return current
    return STAGES[min(STAGES.index(current) + 1, len(STAGES) - 1)]


def storage_plan(customer_allows_text: bool) -> dict:
    """If the customer refuses to keep conversation text, score in flight and discard it."""
    return {"store_text": customer_allows_text,
            "score_when": "later, from storage" if customer_allows_text else "in flight",
            "can_reread_a_bad_answer": customer_allows_text}
