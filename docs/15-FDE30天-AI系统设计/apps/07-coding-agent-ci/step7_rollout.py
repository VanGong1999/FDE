"""Step 7, rollout: shadow with no pull requests, volunteers first, and an off switch."""
STAGES = [("shadow", 0), ("pilot", 100), ("ramp", 500), ("everyone", 2_000)]


def gate(evals: dict, merge_rate: float, revert_rate: float) -> bool:
    return (evals["escapes"] == 0 and evals["weakened_test_prs"] == 0
            and merge_rate >= 0.70 and revert_rate < 0.02)


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    return names[min(names.index(current) + 1, len(names) - 1)] if passed else current


class Switches:
    """Per team and per failure class. Off only stops new attempts: nothing needs undoing."""

    def __init__(self):
        self.on = True
        self.teams_off, self.classes_off = set(), set()

    def may_attempt(self, team: str, failure_class: str) -> bool:
        return self.on and team not in self.teams_off and failure_class not in self.classes_off

    def may_open_pr(self, team: str, failure_class: str, stage: str) -> bool:
        return stage != "shadow" and self.may_attempt(team, failure_class)
