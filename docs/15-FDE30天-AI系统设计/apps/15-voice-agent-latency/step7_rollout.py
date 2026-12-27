"""Step 7, rollout: start with calls nobody answers today, one switch per clinic."""
STAGES = ["offline replay", "after hours, 3 clinics", "daytime overflow",
          "all calls, 1 clinic", "all 40 clinics"]


def gate(median_ms, p95_ms, wrong_cut_in_rate, wrong_patient_bookings, sign_offs: set) -> bool:
    return (median_ms <= 800 and p95_ms <= 1_200 and wrong_cut_in_rate < 0.02
            and wrong_patient_bookings == 0
            and {"compliance", "clinic managers", "front desk"} <= sign_offs)


def next_stage(current: str, passed: bool) -> str:
    if not passed:
        return current
    return STAGES[min(STAGES.index(current) + 1, len(STAGES) - 1)]


class Switchboard:
    def __init__(self):
        self.agent_on = set()

    def route(self, clinic: str, caller_said: str = "") -> str:
        """Saying "front desk" or pressing 0 always reaches a person."""
        if clinic not in self.agent_on or caller_said.lower() in ("0", "front desk"):
            return "front desk"
        return "agent"
