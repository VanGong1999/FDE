import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.llm import ModelDown
from step2_numbers import estimate
from step3_data import CONTRACTOR, EMPLOYEE, strip_personal_details
from step4_request_path import answer
from step5_evals import run_evals
from step6_failures import Assistant
from step7_rollout import next_stage


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["requests_per_day"], 48_000)
        self.assertEqual(n["usd_per_request"], 0.024)

    def test_personal_details_are_removed(self):
        clean = strip_personal_details("Customer: Pat Lee. 12 Oak Street, 555-010-2000.")
        for secret in ("Pat Lee", "Oak Street", "555-010-2000"):
            self.assertNotIn(secret, clean)

    def test_contractor_cannot_see_other_brands(self):
        self.assertEqual(answer("E47?", "NW-40", CONTRACTOR).pages, [])

    def test_new_bulletin_replaces_old_page(self):
        self.assertEqual(answer("E12?", "NW-40", EMPLOYEE).pages, ["B-007"])

    def test_uncited_answer_falls_back_to_the_manual(self):
        result = answer("E47?", "NW-40", EMPLOYEE, model=lambda q, p: "1. Just hit it.")
        self.assertFalse(result.grounded)
        self.assertNotIn("hit it", result.text)

    def test_model_outage_still_returns_pages(self):
        def down(*_):
            raise ModelDown("timeout")
        assistant = Assistant(lambda q, m, u: answer(q, m, u, model=down))
        self.assertIn("M-101", assistant.ask("E47?", "NW-40", EMPLOYEE).text)

    def test_evals_pass(self):
        self.assertTrue(run_evals()["release"])

    def test_failed_gate_rolls_back(self):
        self.assertEqual(next_stage("pilot", False), "shadow")


if __name__ == "__main__":
    unittest.main()
