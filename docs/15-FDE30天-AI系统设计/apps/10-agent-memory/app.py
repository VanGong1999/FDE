#!/usr/bin/env python3
"""Recipe 10: memory for a sales copilot that never crosses accounts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import MemoryStore
from step4_request_path import draft_email, load_memory, remember
from step5_evals import run_evals
from step6_failures import Copilot
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task: ", REQUIREMENTS.task)
    print("Never:", REQUIREMENTS.never)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:30} {value:,}")

    title(3, "Data")
    store = MemoryStore()
    store.write("account", "acct-acme", "budget", "Budget is 100K", "deal", "rep", today=1)
    store.write("account", "acct-acme", "budget", "Budget is 120K", "deal", "rep", today=30)
    print("Two budgets written, loaded:",
          [r["value"] for r in store.active("account", "acct-acme", 31)])

    title(4, "Request path")
    turns = [
        {"speaker": "rep", "text": "rep | tone | preference | Keep emails to three lines"},
        {"speaker": "rep", "text": "account | security | fact | Security review takes six weeks"},
        {"speaker": "assistant", "text": "account | champion | fact | Probably the CFO"},
    ]
    print("Saved:", remember(store, "riya", "acct-acme", turns, today=31))
    print(draft_email(store, "riya", ["dana@acme.test"], "follow up", 32)[1])

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    both = load_memory(store, "riya", ["dana@acme.test", "hank@globex.test"], 32)
    print("Two customers on the thread:", both.note)
    copilot = Copilot(store)
    copilot.up = False
    print("Store down:", copilot.load("riya", ["dana@acme.test"], 32).note)

    title(7, "Rollout")
    passed = gate(scores, precision=0.96, widened_scope=0)
    print("Gate passed:", passed, "-> next:", next_stage("shadow", passed))


if __name__ == "__main__":
    main()
