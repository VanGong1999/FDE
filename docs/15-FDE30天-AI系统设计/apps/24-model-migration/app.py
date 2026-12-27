#!/usr/bin/env python3
"""Recipe 24: move every prompt to a new model before the old one retires."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import NEW, REGISTRY, inventory_problems
from step4_request_path import Router
from step5_evals import person_signs, replay
from step6_failures import deploy_allowed, late_plan
from step7_rollout import advance


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Old model retires in", REQUIREMENTS.days_until_old_model_retires, "days")
    print("Goal:", REQUIREMENTS.goal)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    for p in REGISTRY.values():
        print(f"{p.id:16} owner={p.owner:14} graded by {p.grader}")
    print("Inventory problems:", inventory_problems(REGISTRY) or "none")

    title(4, "Request path")
    router = Router()
    order = "Order 4411, 2 lamps"
    print("Live answer today:", router.handle("extract-order", "user-1", order))
    graders = []
    print("Shadow:", router.shadow("extract-order", order, graders), "-> graders got", repr(graders[0]))

    title(5, "Evals")
    for prompt_id in REGISTRY:
        print(replay(router, prompt_id))
    print("Fix the prompt, pin v2, replay:")
    router.set_pin("extract-order", "v2", NEW)
    print(replay(router, "extract-order"))
    person_signs(router, "refund-policy", "legal", ok=True)

    title(6, "Failure modes")
    print("Deploy with 'model-latest' allowed:", deploy_allowed("model-latest"))
    print("Day 80 with one failure:", late_plan({"a": "pass", "b": "fix"}, days_left=10))

    title(7, "Rollout")
    healthy = {"parse_error_rate": 0.002, "reask_rate": 0.05, "p95_seconds": 3.8, "usd_per_call": 0.0099}
    for _ in range(2):
        print(advance(router, "extraction", healthy, healthy))
    broken = dict(healthy, parse_error_rate=0.01)
    print(advance(router, "extraction", healthy, broken))
    print("Next call uses:", router.route("extract-order", "user-1"))


if __name__ == "__main__":
    main()
