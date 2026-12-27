"""Step 1, clarify: what "done" means and what must never happen."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    listings: int = 500_000_000
    budget_usd: int = 400_000          # hard ceiling
    run_days: int = 5                  # day 1 is the pilot, day 7 is re-runs
    min_rewritten_share: float = 0.995 # the rest keep their text, with a reason
    max_title_chars: int = 80
    never: tuple = ("add a number or brand the seller didn't write",
                    "lose the original text", "spend past the ceiling")


REQUIREMENTS = Requirements()
