"""Step 7, rollout: grow the audience, add sources by sensitivity, keep a switch per source."""
STAGES = [("shadow", 0), ("pilot", 500), ("ramp 1", 5_000), ("ramp 2", 25_000), ("everyone", 50_000)]
SOURCE_ORDER = ["wiki", "fileshares", "sharepoint", "dealrooms"]    # least sensitive first


def gate(evals: dict, security_signed_off: bool) -> bool:
    return evals["leaks"] == 0 and evals["mismatch_rate"] < 0.001 and security_signed_off


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    if not passed:
        return current                      # hold; roll a bad source back with its switch
    return names[min(names.index(current) + 1, len(names) - 1)]


class SourceSwitches:
    def __init__(self):
        self.disabled = set()

    def turn_off(self, source: str):
        """Its documents leave the results. Everything else keeps working."""
        self.disabled.add(source)

    def off(self) -> frozenset:
        return frozenset(self.disabled)
