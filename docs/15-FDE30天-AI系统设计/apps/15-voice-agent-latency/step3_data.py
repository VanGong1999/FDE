"""Step 3, data: a fast slot cache for offering times, the slow system of record for writing."""
from dataclasses import dataclass, field

PATIENTS = {("ana silva", "1961-03-02"): "P1", ("tom reed", "1990-11-20"): "P2"}


@dataclass
class Scheduler:
    """The system of record. The only place a slot is ever taken; the first write wins."""
    open_slots: set = field(default_factory=lambda: {
        ("Dr. Okafor", "Thursday 14:30"), ("Dr. Okafor", "Thursday 15:15"),
        ("Dr. Lee", "Friday 09:00")})
    bookings: dict = field(default_factory=dict)

    def book(self, patient_id, slot) -> bool:
        if slot not in self.open_slots:
            return False
        self.open_slots.remove(slot)
        self.bookings[slot] = patient_id
        return True


class SlotCache:
    """Refreshed every 60 seconds. Possibly stale, so used only to offer times."""

    def __init__(self, scheduler):
        self.scheduler = scheduler
        self.slots = []
        self.refresh()

    def refresh(self):
        self.slots = sorted(self.scheduler.open_slots)

    def offer(self, doctor):
        return [slot for slot in self.slots if slot[0] == doctor]


def identify(name: str, date_of_birth: str):
    """Caller ID is only a hint. Name and date of birth must match a record."""
    return PATIENTS.get((name.lower(), date_of_birth))
