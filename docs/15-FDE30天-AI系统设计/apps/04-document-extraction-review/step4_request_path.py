"""Step 4, request path: cheapest reader, validation, calibrated score, then write exactly once.

    file ─► hash ─► read (pdf / OCR / vision + OCR) ─► validate ─► score
                                                                    │
                    claims system ◄── all clear ────────────────────┤
                    review queue  ◄── anything doubtful ────────────┘
"""
import json
import re
import sqlite3

from common.llm import complete
from step1_clarify import CRITICAL
from step3_data import SCHEMA_VERSION, Field, validate

LABELS = {"policy_number": "Policy", "claimant": "Claimant", "date_of_loss": "Date of loss", "amount": "Amount"}
THRESHOLDS = {"policy_number": 0.97, "claimant": 0.95, "date_of_loss": 0.95, "amount": 0.98}
SYSTEM = ('Extract the claim fields. Reply with JSON only: {"field": {"value": string or null, '
          '"line": line number}}. Fields: ' + ", ".join(LABELS) + ". Never guess an empty box.")


def offline_extractor(doc):
    """Stand-in for the model. For photos it returns the (sometimes wrong) vision reading."""
    def run(_prompt):
        if doc.lane == "photo":
            return json.dumps({f: {"value": v, "line": n} for f, v, n in doc.vision})
        found = {}
        for name, label in LABELS.items():
            for n, (text, _) in enumerate(doc.lines):
                match = re.match(label + r": (.+)", text)
                if match:
                    found[name] = {"value": match.group(1), "line": n}
        return json.dumps(found)
    return run


def extract(doc) -> dict:
    page = "\n".join(f"{n}: {text}" for n, (text, _) in enumerate(doc.lines))
    raw = complete(page, system=SYSTEM, offline=offline_extractor(doc))
    try:
        data = json.loads(raw)
        return {n: Field(data[n].get("value"), int(data[n].get("line", -1))) if data.get(n) else Field()
                for n in LABELS}
    except (ValueError, TypeError, AttributeError):
        return {n: Field() for n in LABELS}          # unreadable output means every field is unread


def raw_score(field: Field, doc) -> float:
    """Built from evidence, never from asking the model how sure it is.

    The evidence: did we get a value, is it on the page where cited, and how sure was OCR.
    On the photo lane, "on the page" means the second reader (OCR) agrees with the vision model.
    """
    if field.value is None or not 0 <= field.line < len(doc.lines):
        return 0.0
    text, confidence = doc.lines[field.line]
    return confidence if str(field.value) in text else 0.2


class Calibrator:
    """Isotonic regression: turns a raw score into the share that were right in labelled history."""

    def __init__(self, history):                     # history: [(raw_score, was_correct), ...]
        tally = {}                                   # score -> [correct, count]
        for score, correct in history:
            row = tally.setdefault(score, [0, 0])
            row[0] += int(correct)
            row[1] += 1
        blocks = []                                  # [lowest score, correct, count]
        for score in sorted(tally):
            blocks.append([score, *tally[score]])
            while len(blocks) > 1 and blocks[-2][1] * blocks[-1][2] >= blocks[-1][1] * blocks[-2][2]:
                _, right, count = blocks.pop()
                blocks[-1][1] += right
                blocks[-1][2] += count
        self.blocks = blocks

    def probability(self, score: float) -> float:
        best = 0.0
        for low, right, count in self.blocks:
            if score >= low:
                best = right / count
        return best


# Made-up labelled history: low scores were often wrong, high ones almost never.
HISTORY = ([(0.2, i < 40) for i in range(100)] + [(0.90, i < 90) for i in range(100)]
           + [(0.97, i < 99) for i in range(100)] + [(0.99, i < 995) for i in range(1000)])


class ClaimsSystem:
    """The writer in front of the claims system. A key it has seen before is ignored."""

    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE claims(key TEXT PRIMARY KEY, record TEXT)")

    def write(self, doc, record: dict) -> bool:
        if validate(record, doc):
            raise ValueError("refusing to write a record that failed validation")
        key = f"{doc.content_hash()}:{SCHEMA_VERSION}"
        row = json.dumps({n: f.value for n, f in record.items()})
        return self.db.execute("INSERT OR IGNORE INTO claims VALUES (?,?)", (key, row)).rowcount == 1

    def count(self) -> int:
        return self.db.execute("SELECT COUNT(*) FROM claims").fetchone()[0]


class Pipeline:
    def __init__(self, claims=None, extractor=extract):
        self.claims = claims or ClaimsSystem()
        self.extractor = extractor
        self.calibrator = Calibrator(HISTORY)
        self.cache = {}              # content hash -> extraction, so a retry doesn't pay twice
        self.review = {}             # doc id -> (doc, record, reasons)
        self.outcome = {}            # doc id -> "written", "duplicate", "review" or "dead letter"

    def doubts(self, doc, record) -> list:
        reasons = validate(record, doc)
        for name in CRITICAL:
            p = self.calibrator.probability(raw_score(record[name], doc))
            if p < THRESHOLDS[name]:
                reasons.append(f"{name}: confidence {p:.2f} below {THRESHOLDS[name]}")
        return reasons

    def process(self, doc) -> str:
        key = doc.content_hash()
        if key not in self.cache:
            self.cache[key] = self.extractor(doc)
        record = self.cache[key]
        reasons = self.doubts(doc, record)
        if reasons:
            self.review[doc.id] = (doc, record, reasons)
            status = "review"
        else:
            status = "written" if self.claims.write(doc, record) else "duplicate"
        self.outcome[doc.id] = status
        return status
