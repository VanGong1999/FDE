"""Step 7, rollout: a calendar with a canary gate, and new text kept beside the old."""
from step3_data import text_hash

CALENDAR = {"day 1": "pilot 1M listings", "day 2": "canary: 50 shards (1%)",
            "days 2-6": "100M a day, loading alongside", "day 7": "re-runs and final report"}


def canary_gate(invented_facts: int, judge_ok: bool, spend: float, forecast: float) -> bool:
    return invented_facts == 0 and judge_ok and spend <= forecast * 1.10


def load(store, catalogue: dict, version: str = "v1") -> dict:
    """Write into a new field, and skip any listing the seller edited since the snapshot."""
    counts = {"loaded": 0, "skipped_edited": 0}
    rows = store.rows("status='rewritten' AND prompt_version=?", (version,))
    for listing_id, _, category, title, input_hash, _ in rows:
        item = catalogue[listing_id]
        if text_hash(item["text"]) != input_hash:
            counts["skipped_edited"] += 1
            continue
        item.update(new_title=title, new_category=category)
        counts["loaded"] += 1
    return counts


def shown_title(item: dict, switched_on: bool) -> str:
    """Rolling back is turning the switch off; the original was never overwritten."""
    return item["new_title"] if switched_on and "new_title" in item else item["text"]
