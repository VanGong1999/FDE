"""Step 1, clarify: the discovery answers, and what is still missing from them."""
import json
from pathlib import Path

EXAMPLE = json.loads((Path(__file__).parent / "answers.example.json").read_text())

# field -> the question to go back and ask
NUMBERS = {
    "analysts": "How many analysts work these alerts?",
    "working_days_per_month": "How many working days a month?",
    "case_hours_per_day": "How many hours a day does an analyst spend on cases?",
    "alerts_per_month": "How many alerts a month?",
    "false_positive_rate": "What share turn out to be fine?",
    "minutes_per_false_positive": "How long does an alert that is fine take?",
    "minutes_per_real_fraud": "How long does a real fraud case take?",
    "target_minutes_per_false_positive": "What handling time would count as success?",
}
COSTS = {
    "analyst_usd_per_hour": "What does an analyst hour cost, fully loaded?",
    "model_usd_per_alert": "What will the model cost per alert?",
}
CONSEQUENCES = {
    "if_nothing_changes": "What happens if nothing changes?",
    "if_the_ai_is_wrong": "What happens when the AI is wrong, and to whom?",
}
UNKNOWN = {"", "tbd", "unknown", "n/a", "?", "someone", "the team"}


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def is_text(value) -> bool:
    return isinstance(value, str) and value.strip().lower() not in UNKNOWN


def missing(answers: dict) -> list:
    """(kind, question) for every number, owner, cost or consequence not yet answered."""
    gaps = []
    for kind, group, fields, valid in (
            ("number", "numbers", NUMBERS, is_number),
            ("cost", "costs", COSTS, is_number),
            ("consequence", "consequences", CONSEQUENCES, is_text)):
        found = answers.get(group) or {}
        gaps += [(kind, question) for key, question in fields.items() if not valid(found.get(key))]
    if not is_text(answers.get("sponsor")):
        gaps.append(("owner", "Who sponsors this and can unblock it?"))
    owners = answers.get("data_owners") or {}
    if not owners:
        gaps.append(("owner", "Which systems does the analyst open, and who owns each?"))
    gaps += [("owner", f"Who owns the {system}?") for system, who in owners.items() if not is_text(who)]
    candidates = answers.get("candidates") or []
    if not candidates:
        gaps.append(("number", "Which use cases came up, and how many minutes would each save?"))
    gaps += [("number", f"How many minutes would '{c.get('name', '?')}' save?")
             for c in candidates if not is_number(c.get("minutes_saved"))]
    return gaps
