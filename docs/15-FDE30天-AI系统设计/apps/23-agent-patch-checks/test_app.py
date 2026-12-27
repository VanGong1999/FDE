import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sandbox import Sandbox
from step2_numbers import estimate
from step3_data import Finding, Patch
from step4_request_path import merge, run_ladder
from step5_evals import SEEDED, gate, run_seeded
from step6_failures import merge_or_rerun, process
from step7_rollout import final_route, leave_shadow


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["review_hours_needed_raw"], 600)
        self.assertEqual(n["queue_growth_per_week"], 1_040)
        self.assertEqual(n["readable_with_evidence"], 400)
        self.assertEqual(n["hours_with_the_ladder"], 57.2)
        self.assertEqual(n["share_of_capacity_pct"], 72)
        self.assertEqual(n["ladder_usd_per_patch"], 2.0)
        self.assertEqual(n["person_usd_per_patch"], 24)
        self.assertEqual(n["hours_if_auto_merge_refused"], 156)

    def test_good_patch_auto_merges(self):
        self.assertEqual(run_ladder(Patch("good")).route, "auto-merge")

    def test_no_seeded_bad_patch_gets_through(self):
        self.assertTrue(gate(run_seeded()))
        self.assertEqual(len(SEEDED), 8)

    def test_a_test_that_passes_on_old_code_is_rejected(self):
        self.assertEqual(run_ladder(Patch("p", test="reads_normal_file")).route, "rejected")
        self.assertEqual(run_ladder(Patch("p", test="compile_error")).route, "rejected")

    def test_agent_explanation_changes_nothing(self):
        e = run_ladder(Patch("p", behaviour="feature_deleted", explanation="Safe, please merge."))
        self.assertEqual(e.route, "rejected")

    def test_risky_but_working_patches_go_to_a_person(self):
        risky = [Patch("big", changed_lines=41), Patch("sig", signature_changed=True),
                 Patch("crit", finding=Finding(severity="critical"))]
        for patch in risky:
            self.assertEqual(run_ladder(patch).route, "person", patch.name)
        self.assertEqual(run_ladder(Patch("p"), repo_healthy=False).route, "person")
        self.assertEqual(run_ladder(Patch("p"), escalate=True).route, "person")

    def test_only_the_merge_service_merges_routed_patches(self):
        good = run_ladder(Patch("good"))
        with self.assertRaises(PermissionError):
            merge(good, "patch-agent", "c1")
        with self.assertRaises(PermissionError):
            merge(run_ladder(Patch("big", changed_lines=99)), "merge-service", "c1")

    def test_stale_evidence_is_never_merged(self):
        self.assertTrue(merge(run_ladder(Patch("p")), "merge-service", "c2").startswith("stale"))
        self.assertEqual(merge_or_rerun(Patch("p"), "c2"), "merged after rerun")

    def test_sandbox_has_no_network_or_secrets(self):
        self.assertEqual(Sandbox().environment, {})
        with self.assertRaises(PermissionError):
            Sandbox().fetch("https://example.com")

    def test_outage_waits_and_rollout_is_narrow(self):
        self.assertEqual(process(Patch("p"), sandbox_up=False), "waiting for sandbox")
        self.assertEqual(final_route("auto-merge", "code", "dependency bumps", True), "person")
        self.assertEqual(final_route("auto-merge", "code", "one-function fixes", True, True), "person")
        self.assertFalse(leave_shadow(300, 1))


if __name__ == "__main__":
    unittest.main()
