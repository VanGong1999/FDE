#!/usr/bin/env python3
"""Recipe 20: the assistant "got worse last week". Prove it and find the cause."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import Complaint, open_questions
from step2_numbers import estimate
from step3_data import LAST_WEEK, THIS_WEEK, Warehouse, redact
from step4_request_path import assistant, model_judge, run_week, score
from step5_evals import QUOTAS, fire_drill, release_gate
from step6_failures import ab_rollback, alerts, reweighted
from step7_rollout import next_stage, storage_plan


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    for question in open_questions(Complaint()):
        print("-", question)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:36} {value:,}")

    title(3, "Data")
    print("Last week:", LAST_WEEK.config_id, LAST_WEEK)
    print("This week:", THIS_WEEK.config_id, THIS_WEEK)
    print(redact("Reach me at pat@example.com about ACCT-88231"))

    title(4, "Request path")
    wh = Warehouse()
    for week, manifest in (("last", LAST_WEEK), ("this", THIS_WEEK)):
        score(wh, run_week(wh, week, manifest), QUOTAS)
    print(f"Quality at a fixed mix: {reweighted(wh, 'last'):.1%} -> {reweighted(wh, 'this'):.1%}")
    print("One judge call:", "good" if model_judge(assistant(0, "demo", "billing", LAST_WEEK)) else "bad")

    title(5, "Evals")
    drill = fire_drill()
    print(drill)
    print("Alerts may page:", release_gate(drill, agreement=0.91))

    title(6, "Failure modes")
    for a in alerts(wh, "last", "this"):
        print(f"ALERT {a['intent']}: {a['before']:.0%} -> {a['after']:.0%} (+/- {a['interval']:.1%})")
        print("  changed:", ", ".join(a["changed"]))
        result = ab_rollback(a["intent"], LAST_WEEK, THIS_WEEK)
        for field, gain in result["gains"].items():
            print(f"  roll back {field:7} -> {gain:+.1%}")
        print("  cause:", result["cause"])

    title(7, "Rollout")
    print("Next stage:", next_stage("alerts in shadow", untagged=0, judge_agreement=0.91,
                                    false_alarms_per_week=0.5))
    print("Customer refuses stored text:", storage_plan(False))


if __name__ == "__main__":
    main()
