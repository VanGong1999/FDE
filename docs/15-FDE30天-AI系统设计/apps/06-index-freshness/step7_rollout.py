"""Step 7, rollout: shadow beside the nightly rebuild, then switch one source at a time."""
SWITCH_ORDER = ["wiki", "docs", "fileshare"]         # best change signal first


def gate(evals: dict, daily_delete_on_time: list, drift_share: float) -> bool:
    """Zero stale probes, 99% of deletes in time for 7 days running, drift under 0.01%."""
    last_week = daily_delete_on_time[-7:]
    return (evals["stale_answers"] == 0 and len(last_week) == 7
            and min(last_week) >= 0.99 and drift_share < 0.0001)


class Rollout:
    def __init__(self):
        self.on_events = []              # sources served by the new pipeline

    def switch_next(self, passed: bool):
        if passed and len(self.on_events) < len(SWITCH_ORDER):
            self.on_events.append(SWITCH_ORDER[len(self.on_events)])
        return list(self.on_events)

    def roll_back(self, source: str):
        """Point that source back at the nightly rebuild."""
        self.on_events.remove(source)

    def served_by(self, source: str) -> str:
        return "event pipeline" if source in self.on_events else "nightly rebuild"
