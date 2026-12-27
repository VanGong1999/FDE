"""Step 7, rollout: evidence for compliance first, then 10 clinicians, then wider."""
STAGES = [("evidence pack", 0), ("pilot", 10), ("three departments", 100), ("whole group", 1_200)]
SIGN_OFFS = ("compliance", "chief medical information officer", "department head")
MAX_MAJOR_EDIT_RATE = 0.25


def pilot_gate(major_edit_rate: float, significant_errors_signed: int, signed_by: set) -> bool:
    return (major_edit_rate < MAX_MAJOR_EDIT_RATE
            and significant_errors_signed == 0
            and set(SIGN_OFFS) <= signed_by)


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    if not passed:
        return current
    return names[min(names.index(current) + 1, len(names) - 1)]


def drafts_visible(department: str, switched_off: set) -> bool:
    """The off switch hides drafts for one department; note writing is unchanged."""
    return department not in switched_off
