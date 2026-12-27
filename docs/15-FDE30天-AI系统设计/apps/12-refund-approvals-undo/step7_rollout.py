"""Step 7, rollout: raise the unreviewed limit one notch at a time, with sign-off."""
STAGES = [("shadow", 0), ("everything reviewed, 10% of traffic", 0),
          ("automatic up to $100", 100), ("hold tier on", 2_000), ("full range", 5_000)]
OWNERS = {"finance", "risk", "support operations", "internal audit"}


def gate(evals: dict, planted_catch_rate: float, signed: set) -> bool:
    return evals["release"] and planted_catch_rate >= 0.95 and OWNERS <= signed


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    if not passed:
        return current
    return names[min(names.index(current) + 1, len(names) - 1)]


def review_pays(wrong_share: float, average_usd: float, review_cost_usd=5.33) -> bool:
    """Move a line only when expected loss per case crosses the cost of a review."""
    return wrong_share * average_usd > review_cost_usd
