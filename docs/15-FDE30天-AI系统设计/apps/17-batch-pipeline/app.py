#!/usr/bin/env python3
"""Recipe 17: rewriting 500 million listings in a week on a fixed budget. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import SNAPSHOT, Store, shard_of
from step4_request_path import BatchAPI, Orchestrator, validate
from step5_evals import category_accuracy, invented_facts_in_staging
from step6_failures import missing, rerun_category
from step7_rollout import CALENDAR, canary_gate, load, shown_title


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print(f"{REQUIREMENTS.listings:,} listings, ${REQUIREMENTS.budget_usd:,} ceiling")
    print("Never:", "; ".join(REQUIREMENTS.never))

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:28} {value:,}")

    title(3, "Data")
    shards = {}
    for listing_id in SNAPSHOT:
        shards.setdefault(f"shard-{shard_of(listing_id, 2)}", []).append(listing_id)
    print(shards)

    title(4, "Request path")
    store, api = Store(), BatchAPI()
    api.expire = {"L2"}                                     # one request times out in the batch
    orchestrator = Orchestrator(store, api)
    for name, ids in shards.items():
        orchestrator.run_shard(name, ids)
    for listing_id, status, category, new_title, _, reason in sorted(store.rows()):
        print(f"  {listing_id} {status:13} {category or reason:8} {new_title or ''}")
    bad = '{"category": "bottles", "title": "Bottle 900 ml", "description": "steel"}'
    print("A rewrite that says 900 ml when the seller wrote 500:", validate(bad, SNAPSHOT["L1"])[1])

    title(5, "Evals")
    invented = invented_facts_in_staging(store)
    print("Golden set category accuracy:", category_accuracy(store), "| invented facts:", invented)

    title(6, "Failure modes")
    before = len(api.batches)
    for name, ids in shards.items():
        Orchestrator(store, api).run_shard(name, ids)       # restart and run everything again
    print("Restarted: new batches paid for =", len(api.batches) - before,
          "| missing:", missing(list(SNAPSHOT), store, "v1"))
    print("Prompt fix for shoes only, re-ran:", rerun_category(orchestrator, "shoes", "v2"))

    title(7, "Rollout")
    for day, what in CALENDAR.items():
        print(f"  {day:9} {what}")
    catalogue = {i: {"text": text} for i, text in SNAPSHOT.items()}
    catalogue["L3"]["text"] = "Contoso desk lamp, price drop"     # seller edited mid-week
    spent = store.spent()
    print("Canary gate:", canary_gate(invented, True, spend=spent, forecast=spent))
    print("Load:", load(store, catalogue))
    print("Switch on: ", shown_title(catalogue["L1"], True))
    print("Switch off:", shown_title(catalogue["L1"], False))


if __name__ == "__main__":
    main()
