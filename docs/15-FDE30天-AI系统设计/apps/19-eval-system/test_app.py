import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.llm import ModelDown
from step1_clarify import CURRENT_PROMPT
from step2_numbers import estimate
from step3_data import golden_set, scrub
from step4_request_path import Verdict, assistant, evaluate, gate
from step5_evals import judge_calibration, missed_regressions, without
from step6_failures import coverage_gaps, tuned_to_the_test
from step7_rollout import may_merge

CASES = golden_set()


def verdicts(failed, never=False):
    return [Verdict(i >= failed, "", never_broken=never and i < failed) for i in range(600)]


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["noise_at_200_cases_points"], 4.5)
        self.assertEqual(n["cases_needed_separate_samples"], 2031)
        self.assertEqual(n["cases_needed_paired"], 523)
        self.assertEqual(n["block_at_net_loss_of"], 12)
        self.assertEqual(n["usd_per_run"], 24.30)
        self.assertEqual(n["minutes_per_run"], 5)

    def test_golden_set_mix(self):
        mix = [sum(c.source == s for c in CASES) for s in ("traffic", "failure", "never")]
        self.assertEqual(mix, [360, 150, 90])

    def test_scrub_is_consistent(self):
        clean = scrub("a@x.com and b@x.com, then a@x.com again")
        self.assertEqual(clean, "user1@example.com and user2@example.com, then user1@example.com again")

    def test_gate_line_is_twelve_cases(self):
        self.assertFalse(gate(CASES, verdicts(0), verdicts(11))["blocked"])
        self.assertTrue(gate(CASES, verdicts(0), verdicts(12))["blocked"])

    def test_one_never_failure_blocks_even_if_scores_hold(self):
        self.assertTrue(gate(CASES, verdicts(1), verdicts(1, never=True))["blocked"])

    def test_unchanged_prompt_passes(self):
        result = evaluate(CURRENT_PROMPT, CURRENT_PROMPT, CASES)
        self.assertEqual((result["blocked"], result["net_cases_lost"]), (False, 0))

    def test_all_ten_seeded_regressions_are_blocked(self):
        self.assertEqual(missed_regressions(CASES), [])

    def test_blocked_change_reports_the_flipped_cases(self):
        result = evaluate(CURRENT_PROMPT, without("CITE"), CASES)
        self.assertEqual(result["flipped"][0][1], "FAIL: no citation")

    def test_unfinished_run_does_not_pass(self):
        def down(system, case):
            raise ModelDown("timeout")
        self.assertTrue(evaluate(CURRENT_PROMPT, CURRENT_PROMPT, CASES, model=down)["blocked"])

    def test_current_version_is_rerun_every_time(self):
        calls = []

        def counting(system, case):
            calls.append(system)
            return assistant(system, case)

        evaluate("a", "b", CASES[:10], model=counting)
        self.assertEqual((calls.count("a"), calls.count("b")), (10, 10))

    def test_judge_calibration(self):
        self.assertEqual(judge_calibration(), {"recall": 0.86, "precision": 0.91, "agreement": 0.97,
                                               "kappa": 0.87, "pass_everything_agreement": 0.88})

    def test_health_checks(self):
        self.assertEqual(coverage_gaps({"billing": 90, "new plan": 10}, CASES), ["new plan"])
        self.assertTrue(tuned_to_the_test(0.04, 0.0))

    def test_override_rules(self):
        drop = {"blocked": True, "never_failures": 0}
        self.assertFalse(may_merge(4, drop, "ana", "ana"))
        self.assertTrue(may_merge(4, drop, "ana", "bo"))
        self.assertFalse(may_merge(4, {"blocked": True, "never_failures": 1}, "ana", "bo"))
        self.assertTrue(may_merge(1, drop, "ana"))


if __name__ == "__main__":
    unittest.main()
