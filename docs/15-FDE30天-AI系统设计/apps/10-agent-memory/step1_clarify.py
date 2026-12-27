"""Step 1, clarify: what is remembered, who owns it and what must never cross."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "3,000 sales reps and their account teams"
    task: str = "Remember facts about each account and each rep's way of working"
    rep_memory_read_by: str = "that rep only"
    account_memory_read_by: str = "whoever can open the account in the CRM right now"
    never: str = "put anything learned about one account into a task for another"
    out_of_scope: tuple = ("learning patterns across customers", "fine-tuning on memory")


REQUIREMENTS = Requirements()
