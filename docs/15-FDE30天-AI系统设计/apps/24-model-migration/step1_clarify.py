"""Step 1, clarify: the date that can't move and what must not change."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    days_until_old_model_retires: int = 90
    goal: str = "no worse on anything users or code depend on"
    done: tuple = ("every prompt has a verdict", "all traffic on the new snapshot",
                   "old snapshot off before the date, with rollback until then")
    out_of_scope: tuple = ("rewriting prompts for new features",)


REQUIREMENTS = Requirements()
