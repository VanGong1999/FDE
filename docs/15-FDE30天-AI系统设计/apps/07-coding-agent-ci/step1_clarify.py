"""Step 1, clarify: define "fixed", and write the never list before anything else."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "2,000 engineers"
    task: str = "For a red CI run, open a pull request with evidence, or leave a note"
    fixed_means: tuple = ("the failing test passes", "the test itself is unchanged or flagged",
                          "affected tests pass in a clean environment", "a person approved")
    never: tuple = ("merge", "approve a review", "push to main or a release branch",
                    "edit CI configuration")
    out_of_scope: tuple = ("flaky-test repair", "tests that need live services",
                           "changes across repositories", "the deploy pipeline")


REQUIREMENTS = Requirements()
