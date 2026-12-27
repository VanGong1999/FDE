"""Step 7, rollout: shadow, pilot, then a ramp behind a flag, with a gate agreed up front."""
STAGES = [("shadow", 0), ("pilot", 200), ("ramp 25%", 2_000), ("ramp 50%", 4_000), ("everyone", 8_000)]


def gate(evals: dict, fix_rate: float, control_fix_rate: float) -> bool:
    """Pass only if the golden set passes and field results are no worse than a control region."""
    return evals["release"] and fix_rate >= control_fix_rate


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    if not passed:
        return "shadow"                      # roll back: technicians keep plain manual search
    return names[min(names.index(current) + 1, len(names) - 1)]
