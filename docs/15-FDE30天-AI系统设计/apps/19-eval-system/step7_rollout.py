"""Step 7, rollout: report, then warn, then block."""
LOG = []


def mode(week: int) -> str:
    if week <= 1:
        return "report"
    return "warn" if week <= 3 else "block"


def may_merge(week: int, result: dict, author: str, override_by: str = "") -> bool:
    """Once blocking: never-failures can't be overridden; a score drop needs a second person."""
    if mode(week) != "block" or not result["blocked"]:
        return True
    if result.get("never_failures", 0):
        return False
    if override_by and override_by != author:
        LOG.append((author, override_by, result.get("net_cases_lost")))
        return True
    return False
