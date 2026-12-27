"""Step 6, failure modes: what happens when the money path lies, repeats or stops."""
import re
from collections import Counter

from step3_data import BillingDown
from step4_request_path import Reply, converse

CLAIM = re.compile(r"\b(credited|refunded|applied a|i've applied)\b", re.IGNORECASE)


def safe_reply(model_text: str, ledger, account: str) -> str:
    """Block any sentence that claims a credit when the ledger shows none."""
    if CLAIM.search(model_text) and ledger.total(account) == 0:
        return "I haven't made any change to your account. A person can look at it for you."
    return model_text


def ask(gateway, account, message, queue: list) -> Reply:
    try:
        return converse(gateway, account, message)
    except BillingDown:
        queue.append((account, message))     # never answer about a bill from memory
        return Reply("I can't see your bill right now. A person will finish this and call you back.", "queued")


def farming_alerts(keys: list, usual_per_hour: dict) -> list:
    """Each credit can be within policy while the pattern is not. Watch each reason code's rate."""
    counts = Counter(key.split(":")[-1] for key in keys)
    return [code for code, n in counts.items() if n > 3 * usual_per_hour.get(code, 0)]


def describe(packet: dict) -> str:
    return (f"{packet['account']} | {packet['intent']} | proposed {packet['proposed_credit']} | "
            f"{packet['why_a_person']}")
