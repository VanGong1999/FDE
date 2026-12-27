"""Step 2, numbers: model cost per lane, reviewer capacity and the errors that slip through."""
from step1_clarify import REQUIREMENTS

DOCS, PAGES_EACH = REQUIREMENTS.documents_per_day, 3
MIX = {"pdf": 0.50, "scan": 0.35, "photo": 0.15}
SMALL_PER_DOC = (3_000 * 1 + 400 * 5) / 1_000_000       # text model, example prices
VISION_PER_DOC = (5_500 * 3 + 400 * 15) / 1_000_000     # vision model, example prices
OCR_PER_PAGE = 1.50 / 1_000
DAYS = 30
REVIEWS_PER_PERSON = int(6.5 * 3600 / 90)               # 90 seconds per flagged document
REVIEW_RATE, AUDIT_SAMPLE, FIELD_ACCURACY, CAUGHT_BY_SCORE = 0.07, 1_000, 0.99, 0.90


def lane_costs() -> dict:
    docs = {lane: DOCS * share for lane, share in MIX.items()}
    return {
        "pdf": docs["pdf"] * SMALL_PER_DOC,
        "scan": docs["scan"] * (PAGES_EACH * OCR_PER_PAGE + SMALL_PER_DOC),
        "photo": docs["photo"] * (VISION_PER_DOC + PAGES_EACH * OCR_PER_PAGE),   # OCR as a second reader
    }


def estimate() -> dict:
    per_day = sum(lane_costs().values())
    reviews = round(DOCS * REVIEW_RATE)
    bad = DOCS * (1 - FIELD_ACCURACY ** len(REQUIREMENTS.critical_fields))
    escaped = bad * (1 - CAUGHT_BY_SCORE)
    return {
        "pages_per_day": DOCS * PAGES_EACH,
        "peak_documents_per_second": round(DOCS * 0.40 / (3 * 3600), 1),
        "model_usd_per_day": round(per_day),
        "model_usd_per_month": round(per_day * DAYS),
        "all_vision_usd_per_month": round(DOCS * VISION_PER_DOC * DAYS),
        "usd_per_review": round(30 * 8 / REVIEWS_PER_PERSON, 2),
        "reviews_per_person_per_day": REVIEWS_PER_PERSON,
        "reviewers_for_7pct": round(reviews / REVIEWS_PER_PERSON),
        "reviewers_for_audit": round(AUDIT_SAMPLE / REVIEWS_PER_PERSON),
        "reviewers_to_review_everything": round(DOCS / REVIEWS_PER_PERSON),
        "docs_with_a_wrong_critical_field": round(bad),
        "escaped_if_review_is_random": round(bad * (1 - REVIEW_RATE)),
        "escaped_if_score_catches_90pct": round(escaped),
        "escaped_rate_of_auto_approved": round(escaped / (DOCS - reviews), 4),
        "reviewers_needed_in_a_3x_surge": round(3 * reviews / REVIEWS_PER_PERSON),
    }
