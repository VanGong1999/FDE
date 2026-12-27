"""Step 5, evals: a random audit of auto-approved records, and gates that must stay at zero."""
import json
import random

from step1_clarify import CRITICAL
from step3_data import SAMPLES
from step4_request_path import Pipeline

# What a person keying each document would type.
GOLD = {
    "DOC-1": ("POL-1001", "Dana Reyes", "2026-11-28", "1280.00"),
    "DOC-2": ("POL-1002", "Sam Okafor", "2026-11-30", "430.50"),
    "DOC-3": ("POL-1003", "Lin Zhao", "2026-12-01", "1280.00"),
    "DOC-4": ("POL-1004", "Maria Costa", None, "300.00"),
    "DOC-5": ("POL-9999", "Dana Reyes", "2026-11-20", "90.00"),
}


def wrong_fields(record: dict, doc_id: str) -> list:
    truth = dict(zip(CRITICAL, GOLD[doc_id]))
    return [n for n in CRITICAL if record[n].value != truth[n]]


def audit(pipeline, docs, sample: int = 1_000, seed: int = 0) -> float:
    """Pick auto-approved documents at random and compare. Reviewed ones can't tell you this."""
    auto = [d for d in docs if pipeline.outcome.get(d.id) == "written"]
    picked = random.Random(seed).sample(auto, min(sample, len(auto)))
    wrong = sum(bool(wrong_fields(pipeline.cache[d.content_hash()], d.id)) for d in picked)
    return wrong / len(picked) if picked else 0.0


def run_evals(docs=SAMPLES) -> dict:
    pipeline = Pipeline()
    for doc in docs:
        pipeline.process(doc)
    written = [json.loads(r) for (r,) in pipeline.claims.db.execute("SELECT record FROM claims")]
    scores = {
        "documents_in": len(docs),
        "missing": len({d.id for d in docs} - set(pipeline.outcome)),       # gate: zero
        "written": len(written),
        "sent_to_review": len(pipeline.review),
        "escaped_error_rate": audit(pipeline, docs),
    }
    scores["release"] = scores["missing"] == 0 and scores["escaped_error_rate"] < 0.005
    return scores
