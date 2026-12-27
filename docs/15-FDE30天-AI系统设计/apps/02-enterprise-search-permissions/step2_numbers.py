"""Step 2, numbers: load, cost, index size and how much one person can see. All inputs are made up."""
STAFF, ACTIVE_SHARE, QUESTIONS_EACH = 50_000, 0.60, 5
BUSIEST_HOUR_SHARE = 0.10
TOKENS_IN, TOKENS_OUT = 6_000, 400
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00   # example prices, check a current price list
WORKING_DAYS = 22
DOCUMENTS, CHUNKS_PER_DOC, KB_PER_VECTOR = 10_000_000, 8, 4
VISIBLE_SHARE = 0.03
UNFILTERED_TOP = 50
ACL_CHANGES_PER_DAY = 200_000
LATENCY_MS = {"expand groups": 10, "search": 200, "rerank": 150, "recheck": 100}
EXACT_SEARCH_LIMIT_CHUNKS = 10_000


def estimate() -> dict:
    requests = round(STAFF * ACTIVE_SHARE * QUESTIONS_EACH)
    per_request = (TOKENS_IN * PRICE_IN_PER_M + TOKENS_OUT * PRICE_OUT_PER_M) / 1_000_000
    month = requests * per_request * WORKING_DAYS
    chunks = DOCUMENTS * CHUNKS_PER_DOC
    return {
        "requests_per_day": requests,
        "peak_requests_per_second": round(requests * BUSIEST_HOUR_SHARE / 3600, 1),
        "usd_per_request": round(per_request, 4),
        "usd_per_day": round(requests * per_request),
        "usd_per_month": round(month),
        "usd_per_employee_per_month": round(month / STAFF, 2),
        "chunks": chunks,
        "vector_gb": round(chunks * KB_PER_VECTOR / 1_000_000),
        "docs_one_person_can_open": round(DOCUMENTS * VISIBLE_SHARE),
        "passages_left_if_filtered_after": UNFILTERED_TOP * VISIBLE_SHARE,
        "acl_changes_per_second": round(ACL_CHANGES_PER_DAY / 86_400, 1),
        "ms_before_the_model_starts": sum(LATENCY_MS.values()),
    }


def search_plan(allowed_documents: int) -> str:
    """A very narrow filter hurts approximate search, so compare small allowed sets exactly."""
    return "exact" if allowed_documents * CHUNKS_PER_DOC <= EXACT_SEARCH_LIMIT_CHUNKS else "approximate"
