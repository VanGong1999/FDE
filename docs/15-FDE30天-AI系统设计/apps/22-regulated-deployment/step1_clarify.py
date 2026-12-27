"""Step 1, clarify: who signs, what may leave, and what compliance would refuse."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    author: str = "the clinician; the model only drafts"
    data_may_leave_the_account: bool = False
    vendor_staff_may_read_it: bool = False
    version_one_does_not: tuple = ("order tests", "suggest diagnoses", "write prescriptions",
                                   "message patients")


REQUIREMENTS = Requirements()

# A wrong item of these kinds can harm a patient, so a change to one is always significant.
HIGH_HARM = ("medication", "dose", "allergy", "diagnosis", "exam")
