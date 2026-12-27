"""Step 1, clarify: who calls the gateway and what it must never do."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "40 product teams, plus finance and security who read its reports"
    task: str = "One way to call any model provider, with keys, limits, fallback and cost per team"
    never: tuple = ("return a provider key to a caller",
                    "let one team's traffic throttle another's",
                    "move a team to a model it has not approved",
                    "hold up a reply to write a log")
    out_of_scope: tuple = ("response caching", "content guardrails", "self-hosted models")
    tiers: tuple = ("1: customer-facing", "2: internal", "3: batch")


REQUIREMENTS = Requirements()
