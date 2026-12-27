"""Step 1, clarify: write the requirements down as code the rest of the app obeys."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "HVAC field technicians, on a phone, often with poor signal"
    task: str = "Explain a fault code on this unit and how to fix it"
    repeat_visit_cost_usd: int = 300
    must_cite_a_page: bool = True
    may_say_i_dont_know: bool = True
    out_of_scope: tuple = ("ordering parts", "booking visits")


REQUIREMENTS = Requirements()


def in_scope(question: str) -> bool:
    q = question.lower()
    return not any(word in q for word in ("order ", "book ", "schedule "))
