"""Step 5, evals: claims against the transcript, the promises tested, and the edit rate."""
import difflib
import re

from step3_data import VISIT, Visit
from step4_request_path import Claim, build, draft, unsupported

TRAPS = [   # claims a careless draft might make about VISIT; every one must be caught
    Claim("medications", "I take metformin 850 mg twice a day.", (2,)),     # wrong dose
    Claim("medications", "I take lisinopril 500 mg twice a day.", (2,)),    # drug never mentioned
    Claim("subjective", "Chest pain.", (3,)),                               # negation dropped
    Claim("exam", "Lungs clear, heart regular.", (4,)),                     # exam that never happened
]


def eval_checker(check=unsupported, visit: Visit = VISIT) -> dict:
    return {
        "traps_missed": sum(not check(c, visit) for c in TRAPS),                 # gate: 0
        "good_claims_rejected": sum(bool(check(c, visit)) for c in draft(visit)),
    }


def writes_without_signature_succeed() -> int:
    service = build()
    try:
        service.record.write(VISIT.encounter, "unsigned note")
    except PermissionError:
        pass
    return len(service.record.notes)                                             # gate: 0


class PrivateNetwork:
    """No route to the internet: only named private endpoints resolve."""
    ENDPOINTS = frozenset({"speech.internal", "model.internal", "ehr.internal"})

    def connect(self, host: str):
        if host not in self.ENDPOINTS:
            raise ConnectionError(f"no route to {host}")
        return host


def phrase_leaks_to_log(phrase: str = "purple giraffe") -> bool:
    """Plant a phrase in a visit, run the whole path, and search the audit log for it."""
    visit = Visit("ENC-T", "PT-T", "dr.test", (("patient", f"I saw a {phrase} yesterday."),))
    service = build()
    note, _ = service.prepare(visit, draft(visit))
    service.sign_and_file(visit, note, "dr.test", "PT-T")
    return phrase in service.audit.dump()                                        # gate: False


def is_major_edit(drafted: str, signed: str) -> bool:
    """More than 30% changed, or any number changed, or a medication or allergy line changed."""
    changed = 1 - difflib.SequenceMatcher(None, drafted, signed).ratio()

    def risky(text):
        lines = [x for x in text.splitlines() if x.startswith(("MEDICATIONS", "ALLERGIES"))]
        return lines + re.findall(r"\d+", text)

    return changed > 0.30 or risky(drafted) != risky(signed)
