#!/usr/bin/env python3
"""Recipe 23: which of an agent's security patches can merge without a person?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import CLAIMS
from step2_numbers import estimate
from step3_data import Patch
from step4_request_path import merge, run_ladder, summary_for_reviewer
from step5_evals import gate, run_seeded
from step6_failures import merge_or_rerun, process
from step7_rollout import final_route, worst_case_rate


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    for claim, proof in CLAIMS.items():
        print(f"{claim:22} proven when {proof}")

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:30} {value:,}")

    title(3, "Data")
    patch = Patch("fix path traversal")
    evidence = run_ladder(patch)
    print(evidence)

    title(4, "Request path")
    print("Route:", evidence.route, "->", merge(evidence, "merge-service", "c1"))
    try:
        merge(evidence, "patch-agent", "c1")
    except PermissionError as error:
        print("Refused:", error)
    big = Patch("rewrite", changed_lines=90)
    print(summary_for_reviewer(big, run_ladder(big)))

    title(5, "Evals")
    result = run_seeded()
    print(result)
    print("Gate passed:", gate(result))

    title(6, "Failure modes")
    print("Main moved:", merge_or_rerun(patch, "c2"))
    print("Sandbox down:", process(patch, sandbox_up=False))

    title(7, "Rollout")
    print(f"0 bad in 300 shadow cases -> bad rate likely under {worst_case_rate(300):.0%}")
    for stage in ("shadow", "dependency bumps", "one-function fixes"):
        print(f"{stage:20} this code fix goes to: {final_route(evidence.route, 'code', stage, True)}")


if __name__ == "__main__":
    main()
