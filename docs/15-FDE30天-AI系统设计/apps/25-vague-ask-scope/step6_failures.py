"""Step 6, failure modes of the engagement: late access and scope creep."""
from step7_rollout import WONT_DO


def readout_week(planned_week: int = 12, weeks_access_is_late: int = 0) -> int:
    """Every week without data moves the readout by a week. Say so early."""
    return planned_week + weeks_access_is_late


def new_ask(request: str, parked: list) -> str:
    """Mid-project asks go on a list for the readout; the written scope doesn't grow."""
    parked.append(request)
    return f"Noted for the day-90 readout. This pilot covers none of: {'; '.join(WONT_DO[:3])}."
