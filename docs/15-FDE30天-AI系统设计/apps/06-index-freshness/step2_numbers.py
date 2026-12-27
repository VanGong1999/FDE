"""Step 2, numbers: why a nightly rebuild can't meet a 5 minute budget. All inputs are made up."""
from step1_clarify import REQUIREMENTS

DOCUMENTS, CHUNKS_EACH, TOKENS_PER_CHUNK, USD_PER_M_TOKENS = 2_000_000, 10, 500, 0.10
CHANGES = {"edit": 24_000, "new": 3_000, "move or rename": 1_800, "delete": 1_200}
FETCHES_PER_SECOND = 50                 # what the customer's IT team allows
BULK_MOVE = 200_000
DELETE_PATH_SECONDS = {"capture": 60, "fast lane": 10, "tombstone write": 1}


def estimate() -> dict:
    crawl_hours = DOCUMENTS / FETCHES_PER_SECOND / 3600
    stale_minutes = (24 + int(crawl_hours)) * 60
    embedded_docs = CHANGES["edit"] + CHANGES["new"]
    all_chunks = embedded_docs * CHUNKS_EACH
    new_chunks_only = CHANGES["edit"] * 2 + CHANGES["new"] * CHUNKS_EACH      # an edit touches 2 of 10
    usd = lambda chunks: chunks * TOKENS_PER_CHUNK / 1e6 * USD_PER_M_TOKENS
    return {
        "chunks": DOCUMENTS * CHUNKS_EACH,
        "changes_per_day": sum(CHANGES.values()),
        "full_crawl_hours": round(crawl_hours, 1),
        "nightly_rebuild_worst_staleness_hours": stale_minutes // 60,
        "times_over_the_delete_budget": stale_minutes * 60 // REQUIREMENTS.delete_budget_seconds,
        "bulk_move_reembed_hours": round(BULK_MOVE / 20 / 3600, 1),
        "bulk_move_as_metadata_minutes": round(BULK_MOVE / 1_000 / 60, 1),
        "embedding_usd_per_day": round(usd(all_chunks), 2),
        "embedding_usd_per_day_with_chunk_hashes": round(usd(new_chunks_only), 2),
        "full_reembed_usd": round(usd(DOCUMENTS * CHUNKS_EACH)),
        "reconcile_listing_seconds": DOCUMENTS // 1_000 // 5,
        "delete_path_seconds": sum(DELETE_PATH_SECONDS.values()),
    }
