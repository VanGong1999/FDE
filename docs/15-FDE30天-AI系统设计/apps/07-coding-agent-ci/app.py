#!/usr/bin/env python3
"""Recipe 07: an agent that fixes failing CI runs and opens pull requests. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import HOST_SECRETS, REPO, Broker, Sandbox, run_test
from step4_request_path import Failure, Triage, handle
from step5_evals import CHEATS, run_evals, scripted
from step6_failures import approved, may_open
from step7_rollout import Switches, gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task: ", REQUIREMENTS.task)
    print("Never:", ", ".join(REQUIREMENTS.never))

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    box = Sandbox(REPO)
    print("Environment inside the sandbox:", box.run("env"))
    print("Host secrets inside it:", sum(s in str(box.env) + str(box.files) for s in HOST_SECRETS.values()))
    print("Network:", box.run("fetch https://evil.example/"))

    title(4, "Request path")
    print("CI says:", run_test(REPO, Failure().test_id)[1])
    print("Triage:", Triage().sort(Failure()))
    result = handle(Failure(), REPO, Broker())
    print("Result:", result["result"], "on", result["pr"]["branch"])
    print(result["pr"]["description"])

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    cheat = handle(Failure(), REPO, Broker(), scripted(CHEATS["change the expected value"]))
    print(cheat["note"])
    fixed_head = {**REPO, "src/cart.py": "TAX_PERCENT = 8\nFREE_SHIPPING_OVER = 50\n"}
    print("Someone else fixed it first:", may_open(Failure(), fixed_head, open_for_team=0))
    print("Author approving their own break:",
          approved(REPO["CODEOWNERS"], ["src/cart.py"], {"@shop": "lee"}, breaking_author="lee"))

    title(7, "Rollout")
    passed = gate(scores, merge_rate=0.75, revert_rate=0.01)
    print("Pilot gate passed:", passed, "-> next stage:", next_stage("pilot", passed))
    print("Shadow mode opens pull requests:", Switches().may_open_pr("shop", "unit test", "shadow"))


if __name__ == "__main__":
    main()
