#!/usr/bin/env python3
"""Recipe 11: a multi-agent research assistant that cites every claim, on a deadline."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate, should_split
from step3_data import SOURCES, FindingStore
from step4_request_path import check, run
from step5_evals import run_evals
from step6_failures import Admission
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task:", REQUIREMENTS.task)
    print("Cited means:", REQUIREMENTS.cited_means)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:36} {value:,}")
    print("Split for 120 sources?", should_split(120, True), "| for 3?", should_split(3, True))

    title(3, "Data")
    store = FindingStore(SOURCES)
    made_up = store.write("northwind", "legal", "No lawsuits.", "No lawsuits.", SOURCES[0].id)
    print("Finding with a quote that is not in its source:", made_up)

    title(4, "Request path")
    brief = run("northwind", store)
    print(brief.text())

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    first = brief.sections["financials"][0]
    print("Number retyped wrongly:", check(first.replace("48", "84"), "northwind", store))
    admission = Admission()
    print("Seven runs at once, admitted:", [admission.request(i) for i in range(7)])

    title(7, "Rollout")
    passed = gate(scores, share_on_time=0.97)
    stage = "one deal team, public sources"
    print("Gate passed:", passed, "| next without sign-off:", next_stage(stage, passed))


if __name__ == "__main__":
    main()
