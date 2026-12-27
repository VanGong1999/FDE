#!/usr/bin/env python3
"""Recipe 05: sales questions in Slack, answered with numbers finance would sign. Runs all seven steps."""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import METRICS, Warehouse
from step4_request_path import answer, validate_sql
from step5_evals import run_evals
from step6_failures import Assistant
from step7_rollout import gate, metrics_to_add, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Users:      ", REQUIREMENTS.users)
    print("When unsure:", REQUIREMENTS.when_unsure)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:40} {value:,}")

    title(3, "Data")
    for name, metric in METRICS.items():
        print(f"{name:12} ({metric.owner}): {metric.meaning}")

    title(4, "Request path")
    warehouse = Warehouse()
    reply = answer(warehouse, "U-NINA", "Net sales last week by store")
    print(reply.text)
    print("SQL:", reply.sql)
    print("Ambiguous:", answer(warehouse, "U-NINA", "Sales last week at the Springfield store").text)
    print("Hand-written bad SQL:", validate_sql("SELECT * FROM daily_sales", []))

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    warehouse.loaded_through = date(2026, 12, 5)        # last night's load hasn't finished
    print(answer(warehouse, "U-NINA", "Sales yesterday").text)
    assistant = Assistant(warehouse)
    for user in ("U-NINA", "U-SAM"):
        result = assistant.ask(user, "Net sales last week", in_channel=True)
        print(f"{user} (visible to {result['visible_to']}): {result['reply'].rows}")

    title(7, "Rollout")
    passed = gate(scores, days_matching_finance_report=10)
    print("Pilot gate passed:", passed, "-> next stage:", next_stage("pilot", passed))
    print("net_sales switched off:",
          answer(warehouse, "U-NINA", "Net sales last week", disabled={"net_sales"}).text)
    print("Add next:", metrics_to_add(["foot traffic", "margin", "foot traffic"]))


if __name__ == "__main__":
    main()
