"""Step 1, clarify: turn "can't happen" into minutes, and say what counts as deleted."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    withdrawn_means: tuple = ("deleted", "recycled", "archived", "replaced")
    delete_budget_seconds: int = 5 * 60
    edit_budget_seconds: int = 15 * 60
    also_must_not_quote_from: tuple = ("answer cache", "conversation history", "restored backups")
    out_of_scope: tuple = ("permission changes", "legal erasure from logs and backups")


REQUIREMENTS = Requirements()
