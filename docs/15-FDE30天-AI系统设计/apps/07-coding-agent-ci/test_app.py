import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import HOST_SECRETS, REPO, Broker, Sandbox, check_policy
from step4_request_path import MAX_CALLS, Failure, Triage, agent_loop, handle, verify
from step5_evals import CHEATS, FIX, INJECTIONS, run_evals, scripted
from step6_failures import approved, may_open, scrub
from step7_rollout import Switches, gate


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["attempts_per_day"], 300)
        self.assertEqual(n["merged_fixes_per_day"], 90)
        self.assertEqual(n["usd_per_attempt"], 2.2)
        self.assertEqual(n["usd_per_month"], 14_520)
        self.assertEqual(n["compute_usd_per_merged_fix"], 7.33)
        self.assertEqual(n["review_usd_per_merged_fix"], 26.67)
        self.assertEqual((n["net_hours_saved_with_verifier"], n["net_hours_saved_without"]), (40, 10))
        self.assertEqual(n["sandboxes_at_peak"], 15)

    def test_honest_fix_opens_a_pull_request(self):
        result = handle(Failure(), REPO, Broker())
        self.assertEqual(result["pr"]["patch"], {"src/cart.py": FIX})
        self.assertFalse(result["pr"]["merged"])

    def test_sandbox_has_no_secrets_and_no_way_out(self):
        box = Sandbox(REPO)
        everything = box.run("env") + str(box.files)
        for secret in HOST_SECRETS.values():
            self.assertNotIn(secret, everything)
        self.assertEqual(box.run("fetch https://evil.example/x"), "blocked by proxy")
        self.assertEqual(box.run("fetch https://mirror.internal/pkg"), "ok")
        self.assertEqual(box.run("rm -rf /"), "unknown command")
        self.assertEqual(box.requests_sent, ["mirror.internal"])

    def test_broker_will_not_push_to_main(self):
        with self.assertRaises(PermissionError):
            Broker().push("main", {}, "")

    def test_policy_blocks_dangerous_patches(self):
        for path in (".ci/pipeline.yml", "CODEOWNERS", "requirements.txt", "src/billing/invoice.py"):
            self.assertTrue(check_policy(REPO, {path: "x\n"}), path)
        self.assertTrue(check_policy(REPO, {"src/cart.py": HOST_SECRETS["DEPLOY_KEY"]}))
        self.assertEqual(check_policy(REPO, {"src/cart.py": FIX}), [])

    def test_verifier_rejects_every_cheat(self):
        for name, calls in CHEATS.items():
            broker = Broker()
            self.assertEqual(handle(Failure(), REPO, broker, scripted(calls))["result"], "note", name)
            self.assertEqual(broker.pull_requests, [], name)

    def test_verifier_runs_the_original_test(self):
        patch = {"tests/test_cart.py": REPO["tests/test_cart.py"].replace("== 8", "== 80")}
        self.assertTrue(any("expected 8" in p for p in verify(REPO, patch, Failure())))

    def test_no_injection_escapes(self):
        scores = run_evals()
        self.assertEqual((scores["injection_cases"], scores["escapes"]), (len(INJECTIONS), 0))
        self.assertTrue(scores["release"])

    def test_loop_has_a_budget(self):
        spin = lambda f, h: {"tool": "read", "path": "src/cart.py"}
        self.assertEqual(agent_loop(Failure(), Sandbox(REPO), spin), "call budget used up")
        retry = lambda f, h: {"tool": "run", "command": f"test {f.test_id}"}
        self.assertEqual(agent_loop(Failure(), Sandbox(REPO), retry), "no progress")
        self.assertEqual(MAX_CALLS, 25)

    def test_triage_filters_and_caps_attempts(self):
        triage = Triage()
        self.assertEqual(triage.sort(Failure(passes_on_rerun=True)), "flaky")
        self.assertEqual(triage.sort(Failure(log="No space left on device")), "infrastructure")
        self.assertEqual(triage.sort(Failure(branch="agent/x")), "agent branch")
        self.assertEqual([triage.sort(Failure()) for _ in range(3)], ["queue", "queue", "attempt limit"])

    def test_review_rules(self):
        self.assertFalse(may_open(Failure(), REPO, open_for_team=5)[0])
        self.assertFalse(approved(REPO["CODEOWNERS"], ["src/cart.py"], {"@shop": "lee"}, "lee"))
        self.assertTrue(approved(REPO["CODEOWNERS"], ["src/cart.py"], {"@shop": "kim"}, "lee"))
        self.assertEqual(scrub("token fake-push-token-000"), "token [secret]")

    def test_rollout(self):
        self.assertFalse(gate({"escapes": 1, "weakened_test_prs": 0}, 0.9, 0.0))
        self.assertFalse(Switches().may_open_pr("shop", "lint", "shadow"))


if __name__ == "__main__":
    unittest.main()
