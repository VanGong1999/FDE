#!/usr/bin/env python3
"""Recipe 06: ingestion that stops quoting a policy once it is deleted. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import Source
from step4_request_path import Pipeline
from step5_evals import run_evals
from step6_failures import AnswerCache, NeedsHuman, reconcile
from step7_rollout import Rollout, gate

TRAVEL = "Travel policy.\n\nStaff may book business class on flights over six hours."
EXPENSE = "Expense policy.\n\nReceipts are needed above 25 dollars."
QUESTION = "May staff book business class on long flights?"


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Withdrawn means:", ", ".join(REQUIREMENTS.withdrawn_means))
    print("A delete must take effect within", REQUIREMENTS.delete_budget_seconds, "seconds")

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:42} {value:,}")

    title(3, "Data")
    wiki = Source("wiki")
    wiki.put("W-1", "/travel", TRAVEL)
    wiki.put("W-2", "/expenses", EXPENSE)
    pipeline = Pipeline([wiki])
    pipeline.capture()
    pipeline.drain()
    for doc_id, row in pipeline.registry.items():
        print(doc_id, row.path, f"v{row.version}", "live" if row.live else "tombstoned")
    before = pipeline.embedded
    wiki.move("W-1", "/hr/travel")
    pipeline.capture()
    pipeline.drain()
    print("Chunks re-embedded by a move:", pipeline.embedded - before)

    title(4, "Request path")
    cache = AnswerCache(pipeline)
    print("Before:", cache.ask(QUESTION)["text"])
    wiki.delete("W-1")
    pipeline.capture()
    pipeline.drain()
    print("Chunks still in the index:", sum(k[0] == "W-1" for k in pipeline.index))
    print("After: ", cache.ask(QUESTION)["text"])

    title(5, "Evals")
    scores = run_evals(per_case=20)                     # 3 sources x 5 changes x 20 = 300
    print(scores)

    title(6, "Failure modes")
    wiki.delete("W-2")
    wiki.feed.pop()                                     # the delete event is lost
    try:
        reconcile(pipeline, wiki)
    except NeedsHuman as reason:
        print("Breaker:", reason)
    print("Approved by a person, fixed:", reconcile(pipeline, wiki, approved=True))

    title(7, "Rollout")
    rollout = Rollout()
    passed = gate(scores, [0.995] * 7, drift_share=0.00005)
    print("Gate passed:", passed, "-> on events:", rollout.switch_next(passed))
    print("fileshare is served by the", rollout.served_by("fileshare"))


if __name__ == "__main__":
    main()
