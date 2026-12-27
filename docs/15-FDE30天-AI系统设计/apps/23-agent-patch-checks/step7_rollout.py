"""Step 7, rollout: widen what may merge without a person, one class of change at a time."""
STAGES = {
    "shadow": set(),
    "dependency bumps": {"dependency"},
    "one-function fixes": {"dependency", "code"},
}


def leave_shadow(cases: int, bad_among_would_be_merges: int) -> bool:
    return cases >= 300 and bad_among_would_be_merges == 0


def worst_case_rate(clean_cases: int) -> float:
    """Rule of three: with zero failures in n cases, the true rate is likely under 3/n."""
    return 3 / clean_cases


def final_route(route: str, kind: str, stage: str, opted_in: bool, everything_to_people: bool = False) -> str:
    if route != "auto-merge":
        return route
    if everything_to_people or not opted_in or kind not in STAGES[stage]:
        return "person"
    return "auto-merge"
