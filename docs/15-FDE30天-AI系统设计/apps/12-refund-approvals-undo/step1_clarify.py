"""Step 1, clarify: who may sign off at each amount, and what can really be undone."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    task: str = "An agent proposes refunds up to $5,000; it never approves its own"
    destination: str = "the original payment method only"
    success: tuple = ("wrong-refund dollars per $1M", "time to decision",
                      "share of wrong refunds recovered")


REQUIREMENTS = Requirements()
AGENT = "ai-agent"
MAX_REFUND = 5_000
APPROVAL_LIMIT = {"lead": 500, "manager": 2_000, "finance": MAX_REFUND}   # dollars per role

# What undo means depends on the payment method and whether money has left.
UNDO = {"held": "cancel: nothing has left",
        "credit": "take back the unspent store credit",
        "card": "cannot be recalled: open a recovery case",
        "bank": "cannot be recalled in general: open a recovery case"}
