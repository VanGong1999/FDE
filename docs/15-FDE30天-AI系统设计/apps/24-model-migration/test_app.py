import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import NEW, OLD, REGISTRY, inventory_problems
from step4_request_path import Router
from step5_evals import judge_pair, person_signs, replay
from step7_rollout import advance

HEALTHY = {"parse_error_rate": 0.002, "reask_rate": 0.05, "p95_seconds": 3.8, "usd_per_call": 0.0099}
USERS = [f"user-{i}" for i in range(2_000)]


def passed_router():
    router = Router()
    router.set_pin("extract-order", "v2", NEW)
    for prompt_id in REGISTRY:
        replay(router, prompt_id)
    person_signs(router, "refund-policy", "legal", ok=True)
    return router


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["calls_per_day"], 3_000_000)
        self.assertEqual(n["old_usd_per_day"], 29_700)
        self.assertEqual(n["new_usd_per_day"], 26_100)
        self.assertEqual(n["bill_falls_pct"], 12)
        self.assertEqual(n["prompts_for_people"], 76)
        self.assertEqual(n["plan_weeks_with_graders"], 9)
        self.assertEqual(n["plan_weeks_all_by_hand"], 16)
        self.assertEqual(n["most_prompts_people_could_review"], 206)
        self.assertEqual(n["replay_run_usd"], 768)

    def test_replay_catches_the_code_fence(self):
        result = replay(Router(), "extract-order")
        self.assertEqual((result["verdict"], result["failures"]), ("fix", ["not valid JSON"]))

    def test_no_canary_without_a_passing_verdict(self):
        router = Router()
        with self.assertRaises(PermissionError):
            router.set_canary("extraction", 1)
        replay(router, "extract-order")
        with self.assertRaises(PermissionError):
            router.set_canary("extraction", 1)

    def test_canary_is_sticky_and_about_the_right_size(self):
        router = passed_router()
        router.set_canary("tagging", 10)
        first = [router.route("tag-ticket", u) for u in USERS]
        self.assertEqual(first, [router.route("tag-ticket", u) for u in USERS])
        self.assertTrue(150 < sum(pin[1] == NEW for pin in first) < 250)

    def test_one_flag_rolls_a_family_back(self):
        router = passed_router()
        router.set_canary("extraction", 100)
        self.assertEqual(router.route("extract-order", "u"), ("v2", NEW))
        bad = dict(HEALTHY, usd_per_call=0.02)
        self.assertIn("cost", advance(router, "extraction", HEALTHY, bad))
        self.assertEqual(router.route("extract-order", "u"), ("v1", OLD))

    def test_aliases_are_refused(self):
        with self.assertRaises(ValueError):
            Router().set_pin("tag-ticket", "v1", "model-latest")
        registry = {"x": replace(REGISTRY["tag-ticket"], id="x", owner="", model="model-latest")}
        self.assertEqual(len(inventory_problems(registry)), 2)

    def test_shadow_cannot_write_or_reach_the_user(self):
        result = Router().shadow("extract-order", "Order 1, 1 lamp", [])
        self.assertEqual(result, {"tools_allowed": ("read_order",), "shown_to_user": None})

    def test_a_judge_that_favours_one_side_decides_nothing(self):
        self.assertEqual(judge_pair("q", "old", "new", judge=lambda _: "A"), "tie")

    def test_person_graded_prompts_wait_for_their_owner(self):
        router = Router()
        self.assertEqual(replay(router, "refund-policy")["verdict"], "review")
        with self.assertRaises(PermissionError):
            person_signs(router, "refund-policy", "marketing", ok=True)


if __name__ == "__main__":
    unittest.main()
