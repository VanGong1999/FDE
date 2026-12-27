"""Step 3, data: where each piece lives, when it is deleted, and logs that never hold text.

The visit below is invented. No real patient data.
"""
import hashlib
import sqlite3
from dataclasses import dataclass

RETENTION_DAYS = {"audio": 7, "transcript": 30, "draft": 30}    # placeholders: compliance sets these


@dataclass(frozen=True)
class Visit:
    encounter: str          # comes from the schedule, never typed by hand
    patient: str
    clinician: str
    turns: tuple            # (speaker, text); turn numbers start at 1


VISIT = Visit("ENC-1", "PT-100", "dr.rivera", (
    ("doctor", "How have you been since we started metformin?"),
    ("patient", "Fine. I take metformin 500 mg twice a day."),
    ("patient", "No chest pain. Penicillin gives me a rash."),
    ("doctor", "Your blood pressure today is 128 over 82."),
))


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


class AuditLog:
    """Append-only: the database itself refuses updates and deletes. Holds ids and hashes only."""

    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript("""
            create table events(n integer primary key, who, action, ref);
            create trigger no_update before update on events begin select raise(abort,'write once'); end;
            create trigger no_delete before delete on events begin select raise(abort,'write once'); end;
        """)

    def add(self, who: str, action: str, ref: str):
        self.db.execute("insert into events(who, action, ref) values(?,?,?)", (who, action, ref))

    def dump(self) -> str:
        return "\n".join("|".join(map(str, row)) for row in self.db.execute("select * from events"))


class Store:
    """Patient data inside the hospital's account, keyed so it can be found and deleted."""

    def __init__(self, audit: AuditLog):
        self.items, self.audit = {}, audit      # (kind, encounter) -> (day created, patient, text)

    def put(self, kind: str, visit: Visit, text: str, day: int = 0):
        self.items[(kind, visit.encounter)] = (day, visit.patient, text)
        self.audit.add("system", f"stored {kind}", f"{visit.encounter} {digest(text)}")

    def delete(self, kind: str, encounter: str):
        if self.items.pop((kind, encounter), None):
            self.audit.add("system", f"deleted {kind}", encounter)

    def purge(self, today: int):
        for (kind, encounter), (day, _, _) in list(self.items.items()):
            if today - day >= RETENTION_DAYS[kind]:
                self.delete(kind, encounter)

    def forget_patient(self, patient: str):
        for (kind, encounter), (_, who, _) in list(self.items.items()):
            if who == patient:
                self.delete(kind, encounter)
