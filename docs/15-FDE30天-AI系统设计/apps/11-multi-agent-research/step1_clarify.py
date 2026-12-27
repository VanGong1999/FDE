"""Step 1, clarify: what "cited" means and what happens when the clock runs out."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "A deal team: associates who write the first-pass brief, partners who read it"
    task: str = "A two to three page brief on a target company, every claim cited"
    cited_means: str = "each factual sentence links to an exact quote in a stored copy of a source"
    deadline_minutes: int = 20
    on_deadline: str = "ship on time and list what was not covered"
    never: tuple = ("state a fact without a citation", "use another deal's data room",
                    "recommend whether to invest")


REQUIREMENTS = Requirements()
WORKSTREAMS = ("financials", "market", "competitors", "customers", "management", "legal")
