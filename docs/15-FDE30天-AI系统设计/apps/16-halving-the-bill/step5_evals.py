"""Step 5, evals: paired comparison, and a cache-leak gate that must read zero."""
import math

from step4_request_path import Gateway, Request


def half_width_separate(pass_rate=0.90, n=500) -> float:
    """95% interval, in points, comparing two different samples."""
    return 1.96 * math.sqrt(2 * pass_rate * (1 - pass_rate) / n) * 100


def half_width_paired(disagree=0.06, n=2_000) -> float:
    """95% interval when both paths answer the same requests."""
    return 1.96 * math.sqrt(disagree / n) * 100


def paired_gate(old: list, new: list, margin_points: float = 1.0) -> bool:
    """old[i] and new[i] are pass/fail on the same request."""
    lost = sum(o and not n for o, n in zip(old, new))
    gained = sum(n and not o for o, n in zip(old, new))
    return (lost - gained) / len(old) * 100 <= margin_points


def cache_leak_test(gateway=None, per_tenant: int = 250) -> dict:
    gateway = gateway or Gateway()
    hits = 0
    for tenant in ("acme", "globex"):
        for i in range(per_tenant):
            request = Request(tenant, f"What is my balance? ({i})", account_data=f"{tenant}-acct-{i}")
            for _ in range(2):                     # ask twice: the second must not be a hit
                hits += gateway.handle(request)[1] == "response cache"
    return {"personal_cache_writes": len(gateway.cache), "personal_cache_hits": hits}
