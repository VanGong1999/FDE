#!/usr/bin/env python3
"""Recipe 04: claim documents into records, with people on the doubtful ones. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import SAMPLES, validate
from step4_request_path import Pipeline, extract
from step5_evals import run_evals
from step6_failures import backlog_alert, noisy_senders, review_order, run_queue
from step7_rollout import next_review_rate


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Critical fields:", ", ".join(REQUIREMENTS.critical_fields))
    print("When unsure:    ", REQUIREMENTS.when_unsure)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    invented = SAMPLES[3]
    print("DOC-4 problems:", validate(extract(invented), invented))

    title(4, "Request path")
    pipeline = Pipeline()
    run_queue(pipeline, SAMPLES)
    for doc in SAMPLES:
        reasons = pipeline.review.get(doc.id, ("", "", []))[2]
        print(f"{doc.id} ({doc.lane:5}) -> {pipeline.outcome[doc.id]}", reasons[:1] or "")

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    print("Same document delivered again:", pipeline.process(SAMPLES[0]), "| records:", pipeline.claims.count())
    print("Review order:", review_order(pipeline))
    print(backlog_alert(pipeline, capacity=2))
    print("Senders to look at:", noisy_senders(pipeline, SAMPLES))

    title(7, "Rollout")
    good_fortnight = [scores["escaped_error_rate"]] * 14
    print("Review rate 100% ->", next_review_rate(1.00, good_fortnight, scores["missing"] == 0))
    print("One bad day at 7% ->", next_review_rate(0.07, good_fortnight + [0.02], True))


if __name__ == "__main__":
    main()
