"""Step 1, clarify: turn "it got worse" into a question the data can answer."""
from dataclasses import dataclass

# Each meaning of "worse" points at different parts of the system.
MEANINGS = {
    "wrong answers": ("index", "model"),
    "more refusals": ("prompt", "model"),
    "slower replies": ("tools", "model"),
    "vaguer answers": ("prompt", "model"),
}


@dataclass(frozen=True)
class Requirements:
    confirm_within_days: int = 1
    needs_confidence_interval: bool = True
    may_slow_or_fail_a_user_request: bool = False
    out_of_scope: tuple = ("automatic rollback", "per-user personalisation")


REQUIREMENTS = Requirements()


@dataclass(frozen=True)
class Complaint:
    meaning: str = ""
    who: str = ""
    since: str = ""


def open_questions(c: Complaint) -> list:
    """What still has to be asked before the complaint can be tested."""
    questions = []
    if c.meaning not in MEANINGS:
        questions.append("Which kind of worse: " + ", ".join(MEANINGS) + "?")
    if not c.who:
        questions.append("For which users or which kind of question?")
    if not c.since:
        questions.append("Since what date? What was running before and after?")
    return questions
