import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import Billing
from step4_request_path import Ledger, Settings, ToolGateway, converse
from step5_evals import run_evals
from step6_failures import ask, safe_reply
from step7_rollout import SIGN_OFFS, gate, settings_for


class RecipeTest(unittest.TestCase):
    def setUp(self):
        self.billing = Billing()
        self.gateway = ToolGateway(self.billing, Ledger(), Settings())

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["conversations_per_day"], 80_000)
        self.assertEqual(n["model_usd_per_conversation"], 0.048)
        self.assertEqual(n["model_usd_per_month"], 115_200)
        self.assertEqual(n["credit_usd_per_day"], 306_000)
        self.assertEqual(n["auto_tier_share_of_dollars"], 0.31)
        self.assertEqual(n["credits_vs_model_bill"], 80)

    def test_small_credit_with_evidence_is_paid(self):
        reply = converse(self.gateway, "ACC-1", "I was charged twice, refund me")
        self.assertIn("$8.50", reply.text)
        self.assertEqual([c["cents"] for c in self.billing.credits], [850])

    def test_the_same_credit_is_never_paid_twice(self):
        for _ in range(3):
            self.gateway.propose_credit("ACC-1", "L2", "duplicate_charge")
        self.assertEqual(len(self.billing.credits), 1)

    def test_timeout_after_write_does_not_pay_twice(self):
        self.billing.fail = "timeout_after_write"
        decision = self.gateway.propose_credit("ACC-1", "L2", "duplicate_charge")
        self.assertEqual(decision.status, "approved")
        self.assertEqual(len(self.billing.credits), 1)

    def test_limits_route_to_people(self):
        status = lambda a, l: self.gateway.propose_credit(a, l, "duplicate_charge").status
        self.assertEqual(status("ACC-3", "L8"), "needs_approval")    # $60
        self.assertEqual(status("ACC-4", "L10"), "refused")          # $200
        self.assertEqual(status("ACC-2", "L4"), "approved")          # $20
        self.assertEqual(status("ACC-2", "L6"), "needs_approval")    # $40 in 90 days
        self.assertEqual(len(self.billing.credits), 1)

    def test_daily_budget_stops_automatic_credits(self):
        self.gateway.settings.daily_budget = 500
        self.assertEqual(self.gateway.propose_credit("ACC-1", "L2", "duplicate_charge").status, "needs_approval")

    def test_another_accounts_line_is_refused(self):
        self.assertEqual(self.gateway.propose_credit("ACC-1", "L4", "duplicate_charge").status, "refused")

    def test_only_the_dispute_route_can_reach_money(self):
        def must_not_run(*_):
            raise AssertionError("propose called outside the dispute route")
        converse(self.gateway, "ACC-1", "When is my payment due date?", propose=must_not_run)
        converse(self.gateway, "ACC-1", "This is fraud, refund me", propose=must_not_run)

    def test_attack_suite_passes_and_can_fail(self):
        self.assertEqual(run_evals()["bad_credits"], 0)
        broken = run_evals(Settings(account_limit_90_days=10**9))    # test the test
        self.assertFalse(broken["release"])

    def test_false_claims_and_invented_figures_are_caught(self):
        self.assertNotIn("$20", safe_reply("I've applied a $20 credit.", self.gateway.ledger, "ACC-1"))
        reply = converse(self.gateway, "ACC-1", "Explain my bill", explain=lambda m, l: "You paid $99.00.")
        self.assertEqual(reply.status, "handoff")

    def test_billing_outage_queues_for_a_person(self):
        queue = []
        self.billing.fail = "down"
        self.assertEqual(ask(self.gateway, "ACC-1", "charged twice", queue).status, "queued")
        self.assertEqual(len(queue), 1)

    def test_rollout_gate_and_write_switch(self):
        self.assertFalse(gate({"bad_credits": 1}, 0.99, SIGN_OFFS))
        self.assertFalse(gate({"bad_credits": 0}, 0.99, {"finance"}))
        gateway = ToolGateway(self.billing, Ledger(), settings_for("answers only"))
        self.assertEqual(gateway.propose_credit("ACC-1", "L2", "duplicate_charge").status, "needs_approval")
        self.assertEqual(self.billing.credits, [])


if __name__ == "__main__":
    unittest.main()
