"""Step 3, data: documents, the typed record and validation in code.

Every document is made up. `lines` is what the text layer or OCR returns, with a
confidence per line. `vision` is what a vision model claims to read from a photo.
"""
import hashlib
import re
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher

SCHEMA_VERSION = "claim-v1"
POLICIES = {"POL-1001": "Dana Reyes", "POL-1002": "Sam Okafor", "POL-1003": "Lin Zhao",
            "POL-1004": "Maria Costa"}


@dataclass(frozen=True)
class Document:
    id: str
    lane: str                  # pdf, scan or photo
    sender: str
    received: date
    lines: tuple               # ((text, confidence), ...)
    vision: tuple = ()         # ((field, value, line_number), ...) for photos

    def content_hash(self) -> str:
        return hashlib.sha256(repr((self.lines, self.vision)).encode()).hexdigest()[:16]


@dataclass
class Field:
    value: object = None       # every field may be empty: nobody should invent a value
    line: int = -1             # where on the page it was read


def form(policy, claimant, loss, amount, conf=0.99) -> tuple:
    return ((f"Policy: {policy}", conf), (f"Claimant: {claimant}", conf),
            (f"Date of loss: {loss}", conf), (f"Amount: {amount}", conf))


DAY = date(2026, 12, 4)
SAMPLES = [
    Document("DOC-1", "pdf", "broker", DAY, form("POL-1001", "Dana Reyes", "2026-11-28", "1280.00")),
    Document("DOC-2", "scan", "mailroom", DAY, form("POL-1002", "Sam Okafor", "2026-11-30", "430.50", 0.98)),
    # Smudged amount: the vision model reads a confident 1250, OCR reads 1280.
    Document("DOC-3", "photo", "mobile", DAY, form("POL-1003", "Lin Zhao", "2026-12-01", "1280.00", 0.97),
             (("policy_number", "POL-1003", 0), ("claimant", "Lin Zhao", 1),
              ("date_of_loss", "2026-12-01", 2), ("amount", "1250.00", 3))),
    # The date box is blank, and the vision model fills it in anyway.
    Document("DOC-4", "photo", "mobile", DAY, form("POL-1004", "Maria Costa", "", "300.00", 0.97),
             (("policy_number", "POL-1004", 0), ("claimant", "Maria Costa", 1),
              ("date_of_loss", "2026-12-02", 2), ("amount", "300.00", 3))),
    # Perfectly legible, but the policy does not exist.
    Document("DOC-5", "pdf", "email", DAY, form("POL-9999", "Dana Reyes", "2026-11-20", "90.00")),
]


def parse_date(text):
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        return None


def validate(record: dict, doc: Document) -> list:
    """Format, business rules, lookup, then grounding. Returns a list of problems."""
    problems = []
    value = {name: field.value for name, field in record.items()}
    policy = str(value.get("policy_number") or "")
    loss = parse_date(value.get("date_of_loss"))
    if not re.fullmatch(r"POL-\d{4}", policy):
        problems.append("policy_number: bad format")
    if loss is None:
        problems.append("date_of_loss: missing or not a date")
    elif loss > doc.received:
        problems.append("date_of_loss: after the document arrived")
    if not re.fullmatch(r"\d+(\.\d\d)?", str(value.get("amount") or "")):
        problems.append("amount: not a number")
    if policy not in POLICIES:
        problems.append("policy_number: no such policy")
    elif SequenceMatcher(None, POLICIES[policy].lower(), str(value.get("claimant")).lower()).ratio() < 0.8:
        problems.append("claimant: does not match the policyholder")
    for name, field in record.items():
        if field.value is not None and not grounded(field, doc):
            problems.append(f"{name}: not found where it was said to be")
    return problems


def grounded(field: Field, doc: Document) -> bool:
    return 0 <= field.line < len(doc.lines) and str(field.value) in doc.lines[field.line][0]
