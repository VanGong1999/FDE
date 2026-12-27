"""Step 1, clarify: which fields cost money when wrong, and how many reviewers there are."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    documents_per_day: int = 200_000
    critical_fields: tuple = ("policy_number", "claimant", "date_of_loss", "amount")
    reviewers: int = 60
    record_within_hours: int = 4
    reviewed_record_within_hours: int = 24
    when_unsure: str = "send it to a person"
    out_of_scope: tuple = ("deciding whether to pay", "fraud detection")


REQUIREMENTS = Requirements()
CRITICAL = REQUIREMENTS.critical_fields
