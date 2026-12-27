"""Step 7, rollout: canary by family, lowest risk first, with triggers set before the start."""
from step4_request_path import Router

ORDER = ["tagging", "extraction", "summaries", "regulated"]
STEPS = [1, 10, 50, 100]


def triggers(old: dict, new: dict) -> list:
    """Each dict: parse_error_rate, reask_rate, p95_seconds, usd_per_call."""
    fired = []
    if new["parse_error_rate"] > 2 * old["parse_error_rate"]:
        fired.append("parse errors")
    if new["reask_rate"] - old["reask_rate"] >= 0.01:
        fired.append("re-asks")
    if new["p95_seconds"] > 1.2 * old["p95_seconds"]:
        fired.append("latency")
    if new["usd_per_call"] > 1.15 * old["usd_per_call"]:
        fired.append("cost")
    return fired


def advance(router: Router, family: str, old: dict, new: dict) -> str:
    fired = triggers(old, new)
    if fired:
        router.rollback(family)
        return "rolled back: " + ", ".join(fired)
    now = router.percent.get(family, 0)
    router.set_canary(family, next((s for s in STEPS if s > now), 100))
    return f"{family} at {router.percent[family]}%"
