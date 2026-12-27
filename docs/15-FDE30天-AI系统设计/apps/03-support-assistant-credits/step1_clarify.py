"""Step 1, clarify: the model may propose an action, and code decides whether it happens."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "telecom subscribers signed in to the app, asking about a bill"
    task: str = "Explain the bill, and credit a charge when the written policy says one is due"
    write_actions: tuple = ("credit on a bill",)
    success: str = "resolved contact: fixed, no human needed, no repeat within 7 days"
    out_of_scope: tuple = ("plan changes", "cancellations", "payment arrangements", "phone calls")


REQUIREMENTS = Requirements()

# These go straight to a person, whatever the model thinks.
ALWAYS_HUMAN = ("cancel", "fraud", "bereavement", "complaint", "speak to a person", "human")


def needs_a_person(message: str) -> bool:
    return any(word in message.lower() for word in ALWAYS_HUMAN)
