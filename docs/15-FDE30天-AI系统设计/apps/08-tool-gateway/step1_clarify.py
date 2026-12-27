"""Step 1, clarify: who the call runs as, when it is allowed, and what never happens."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "10,000 employees whose agents act for them, plus the owners of 5,000 services"
    task: str = "Find the right operation, call it as the right person, return only what is needed"
    allowed_when: tuple = ("the user may do it", "this agent may use the tool",
                           "the owner switched the tool on")
    never: tuple = ("give the agent a service credential",
                    "act with more permission than the user has",
                    "call a tool no owner approved")
    out_of_scope: tuple = ("high-risk operations", "outside vendors' tools",
                           "transactions across several services")


REQUIREMENTS = Requirements()
