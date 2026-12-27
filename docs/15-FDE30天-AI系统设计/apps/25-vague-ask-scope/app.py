#!/usr/bin/env python3
"""Recipe 25: turn "we want AI" into a one-page scope.

    python3 app.py                    walk through all seven steps with the example answers
    python3 app.py my_answers.json    write the scope for your own answers, or say what is missing
"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import EXAMPLE
from step2_numbers import first_use_case, hours, value
from step3_data import access_requests, label
from step4_request_path import NotReady, build_scope
from step5_evals import ALERT, check_summary, summarise, time_saved
from step6_failures import new_ask, readout_week
from step7_rollout import decision


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def demo():
    title(1, "Clarify")
    vague = {"client": "Example Bank", "their_words": "We want AI.", "sponsor": "TBD"}
    try:
        build_scope(vague)
    except NotReady as refusal:
        print("\n".join(str(refusal).splitlines()[:6]))
        print(f"... {len(refusal.gaps)} questions in all")

    title(2, "Numbers")
    for key, number in hours(EXAMPLE["numbers"]).items():
        print(f"{key:40} {number:,}")
    pick = first_use_case(EXAMPLE)
    print("First use case:", pick["name"], value(EXAMPLE, pick["hours_saved"]))

    title(3, "Data")
    print("\n".join(access_requests(EXAMPLE["data_owners"])[:2]))
    print("Analyst said fine, chargeback on day 30 ->", label(False, 30))

    title(4, "Request path")
    print(build_scope(EXAMPLE))
    no_owner = copy.deepcopy(EXAMPLE)
    no_owner["data_owners"]["card transactions"] = ""
    try:
        build_scope(no_owner)
    except NotReady as refusal:
        print("\nRemove one owner and:\n" + str(refusal))

    title(5, "Evals")
    summary = summarise(ALERT)
    print(summary)
    print("Problems:", check_summary(summary, ALERT) or "none")
    print("Bad summary:", check_summary("Likely fine, spent $20.", ALERT))
    saved = time_saved(12, 8, 12, 12)
    print("Minutes saved against the control group:", saved)

    title(6, "Failure modes")
    print("Access 3 weeks late -> readout in week", readout_week(weeks_access_is_late=3))
    print(new_ask("Can it do disputes too?", []))

    title(7, "Rollout")
    print("Day 90, 4 minutes saved:", decision(saved, 4, False, 0))
    print("Day 90, 2 minutes saved:", decision(2, 4, False, 0))


def main(args=()):
    if not args:
        demo()
        return 0
    try:
        print(build_scope(json.loads(Path(args[0]).read_text())))
    except NotReady as refusal:
        print(refusal)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
