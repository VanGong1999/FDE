"""Step 7, rollout: ten signed metrics first, a gate, and a switch per metric."""
from collections import Counter

STAGES = [("shadow", 0), ("pilot", 50), ("wider", 250), ("everyone", 1_000)]


def gate(evals: dict, days_matching_finance_report: int) -> bool:
    return evals["access_leaks"] == 0 and evals["wrong"] <= 0.02 and days_matching_finance_report >= 10


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    return names[min(names.index(current) + 1, len(names) - 1)] if passed else current


def metrics_to_add(refused_log: list, top: int = 3) -> list:
    """The questions we had to refuse are the backlog for the semantic layer."""
    return [topic for topic, _ in Counter(refused_log).most_common(top)]
