"""Step 7, rollout: least risky first, a 5% holdout, and a switch per feature."""
import hashlib

ORDER = [("weeks 2-3", ("prompt caching", "batch")), ("weeks 4-5", ("trim context",)),
         ("weeks 6-10", ("response cache", "small model first"))]
HOLDOUT_PERCENT = 5


def levers_for(feature: str, user_id: str, enabled: set, switched_off: set) -> set:
    """The holdout and a switched-off feature both stay on the old, expensive path."""
    bucket = int(hashlib.sha256(user_id.encode()).hexdigest(), 16) % 100
    if bucket < HOLDOUT_PERCENT or feature in switched_off:
        return set()
    return set(enabled)


def growth_report(old_bill: float, new_bill: float, growth: float = 0.30) -> dict:
    return {"invoice_after_growth": round(new_bill * (1 + growth), -3),
            "invoice_without_changes": round(old_bill * (1 + growth), -3),
            "cut_at_baseline_traffic": round((1 - new_bill / old_bill) * 100)}
