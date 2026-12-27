#!/usr/bin/env python3
"""Recipe 01: an assistant for HVAC field technicians. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import CONTRACTOR, EMPLOYEE, strip_personal_details
from step5_evals import run_evals
from step6_failures import Assistant
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Users:", REQUIREMENTS.users)
    print("Task: ", REQUIREMENTS.task)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    print(strip_personal_details("Customer: Pat Lee. 12 Oak Street, 555-010-2000. Replaced capacitor."))

    title(4, "Request path")
    assistant = Assistant()
    print("Q: Unit NW-40 shows E47. How do I fix it?")
    print(assistant.ask("Unit shows E47. How do I fix it?", "NW-40", EMPLOYEE).text)

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    print("Contractor, brand not certified:", assistant.ask("E47?", "NW-40", CONTRACTOR).text)
    print("No signal:", assistant.ask("E12?", "NW-40", EMPLOYEE, online=False).text)
    print("Back online, answered:", len(assistant.reconnect()), "queued question")

    title(7, "Rollout")
    passed = gate(scores, fix_rate=0.76, control_fix_rate=0.72)
    print("Pilot gate passed:", passed, "-> next stage:", next_stage("pilot", passed))


if __name__ == "__main__":
    main()
