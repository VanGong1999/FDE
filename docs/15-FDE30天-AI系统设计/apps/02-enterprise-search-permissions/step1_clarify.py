"""Step 1, clarify: a leaked answer is worse than no answer, so every doubt means "leave it out"."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "50,000 bank employees, from branch staff to compliance officers"
    task: str = "Ask in plain words, get a short answer with links to the documents"
    when_unsure: str = "leave the document out (fail closed)"
    revoked_access_takes_effect: str = "within minutes"
    out_of_scope: tuple = ("email", "chat messages", "anything customer-facing")


REQUIREMENTS = Requirements()

# One message for "no such document" and "you may not open it", so a reply never
# reveals that a hidden document exists.
NO_RESULT = "I couldn't find anything on that in the documents available to you."
