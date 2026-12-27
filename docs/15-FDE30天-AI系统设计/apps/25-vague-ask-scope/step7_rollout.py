"""Step 7, rollout: the 90-day plan, what is left out, and the decision at the end."""
PLAN = [
    ("1-2", "access requests, baseline timings, model risk and security intake"),
    ("3-6", "build, replay past alerts, blind time study, shadow mode"),
    ("7-10", "pilot with 20 analysts, the other analysts as the comparison group"),
    ("11-12", "readout against the success number"),
]

WONT_DO = [
    "close or auto-close any alert",
    "change the scoring model or rules",
    "contact customers",
    "write to any bank system except our own decision log",
    "take on money-laundering or dispute work",
]


def decision(minutes_saved: float, target_saved: float, missed_fraud_rose: bool,
             invented_facts: int) -> str:
    if missed_fraud_rose or invented_facts:
        return "stop and fix"
    if minutes_saved >= target_saved:
        return "expand to everyone"
    if minutes_saved >= target_saved / 2:
        return "expand where it worked, fix the rest, report against the original number"
    return "do not expand"
