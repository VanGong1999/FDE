"""Step 5, evals: check the proposed summary for invented facts, and measure against a control group."""
import json
import re

from common.llm import complete

ALERT = {"amount": "$940", "merchant": "Lamp World", "country": "PT", "usual_country": "GB",
         "reason": "first purchase abroad"}
BANNED = ("likely", "recommend", "false positive", "should close", "risk score")


def summarise(facts: dict) -> str:
    return complete(json.dumps(facts),
                    system="Describe this alert in two sentences using only these facts. "
                           "No score, no verdict, no recommendation.",
                    offline=lambda _: f"Flagged for {facts['reason']}: {facts['amount']} at "
                                      f"{facts['merchant']} in {facts['country']}. "
                                      f"This customer usually pays in {facts['usual_country']}.")


def check_summary(text: str, facts: dict) -> list:
    """Every amount or number must be a fetched fact, and the analyst decides, not the model."""
    known = " ".join(str(v) for v in facts.values())
    problems = [f"not in the records: {x}" for x in re.findall(r"\$?\d+", text) if x not in known]
    if facts["reason"] not in text:
        problems.append("does not say why the alert fired")
    problems += [f"tells the analyst what to decide: '{w}'" for w in BANNED if w in text.lower()]
    return problems


def time_saved(pilot_before, pilot_after, control_before, control_after) -> float:
    """Difference in differences, so a quiet week doesn't count as a win."""
    return (pilot_before - pilot_after) - (control_before - control_after)
