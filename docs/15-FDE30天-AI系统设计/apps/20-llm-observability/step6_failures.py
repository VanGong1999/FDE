"""Step 6, failure modes: find the slice that dropped, the versions that moved, then prove which one."""
from dataclasses import asdict, replace
from math import sqrt

from step2_numbers import INTENTS
from step4_request_path import assistant, code_check

MIN_DROP = 0.03


def changed_fields(old, new) -> dict:
    a, b = asdict(old), asdict(new)
    return {k: (a[k], b[k]) for k in a if a[k] != b[k]}


def alerts(wh, before: str, after: str) -> list:
    """A slice alerts when the whole confidence interval of its drop is above zero."""
    found = []
    for intent in INTENTS:
        (g1, n1), (g2, n2) = wh.quality(before, intent), wh.quality(after, intent)
        if not n1 or not n2:
            continue
        p1, p2 = g1 / n1, g2 / n2
        half = 1.96 * sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
        if p1 - p2 >= MIN_DROP and p1 - p2 - half > 0:
            old = wh.manifests[wh.configs(before, intent)[0]]
            new = wh.manifests[wh.configs(after, intent)[0]]
            found.append({"intent": intent, "before": p1, "after": p2, "interval": half,
                          "changed": changed_fields(old, new)})
    return found


def reweighted(wh, week: str, mix: dict = INTENTS) -> float:
    """Overall quality at a fixed question mix, so a change in what users ask can't fake a drop."""
    total = 0.0
    for intent, share in mix.items():
        good, n = wh.quality(week, intent)
        total += share * good / n
    return total


def ab_rollback(intent: str, old, new, n: int = 800) -> dict:
    """Roll back one component at a time for half the slice and measure each arm."""
    def rate(manifest):
        return sum(code_check(assistant(i, "ab", intent, manifest)) for i in range(n)) / n

    control = rate(new)
    gains = {field: rate(replace(new, **{field: was})) - control
             for field, (was, _) in changed_fields(old, new).items()}
    cause = max(gains, key=gains.get)
    return {"control": control, "gains": gains, "cause": cause if gains[cause] >= MIN_DROP else None}
