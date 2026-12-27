"""Step 1, clarify: a believable wrong number is worse than "I can't answer that"."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "1,000 operations managers who don't write SQL, asking in Slack"
    task: str = "Lookups and comparisons on sales"
    owner_of_definitions: str = "finance"
    access: str = "managers see their own region"
    when_unsure: str = "ask or refuse, never guess a number"
    out_of_scope: tuple = ("forecast", "why did", "update", "delete")


REQUIREMENTS = Requirements()


def in_scope(question: str) -> bool:
    return not any(word in question.lower() for word in REQUIREMENTS.out_of_scope)
