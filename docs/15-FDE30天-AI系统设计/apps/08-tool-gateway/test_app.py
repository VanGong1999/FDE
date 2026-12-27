import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import (DIRECTORY_AGENT, ENGINEER, HELPDESK_AGENT, SUPPORT_REP,
                        build_registry)
from step4_request_path import Gateway, NeedsConfirmation, Refused
from step5_evals import run_evals
from step6_failures import NoIdentityProvider, Session
from step7_rollout import next_ring, switch_off

STATUS, CREATE = "payments.refunds.get_status", "payments.refunds.create"
ORDER = {"order_id": "A-1"}
REFUND = {"order_id": "A-1", "amount": 40}


class GatewayTest(unittest.TestCase):
    def setUp(self):
        self.gw = Gateway(build_registry())

    def call(self, name, args, **kw):
        return self.gw.call(name, args, SUPPORT_REP, HELPDESK_AGENT, **kw)

    def approval(self):
        with self.assertRaises(NeedsConfirmation) as ask:
            self.call(CREATE, REFUND, key="k1")
        return ask.exception.approval

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["catalogue_tokens"], 15_000_000)
        self.assertEqual(n["context_windows_needed"], 75)
        self.assertEqual(n["search_then_fetch_tokens"], 1_800)
        self.assertEqual(n["tool_calls_per_day"], 300_000)
        self.assertEqual(n["peak_calls_per_second"], 12.5)
        self.assertEqual(n["usd_saved_per_month"], 108_900)

    def test_all_three_must_agree(self):
        for user, agent in ((ENGINEER, HELPDESK_AGENT), (SUPPORT_REP, DIRECTORY_AGENT)):
            with self.assertRaises(Refused):
                self.gw.call(STATUS, ORDER, user, agent)
        self.gw.registry.tools[STATUS].status = "draft"
        with self.assertRaises(Refused):
            self.call(STATUS, ORDER)
        self.assertEqual(self.gw.services.calls, [])

    def test_search_hides_tools_the_user_cannot_call(self):
        found = self.gw.search("employee directory refund", ENGINEER, DIRECTORY_AGENT)
        self.assertEqual([n for n, _ in found], ["hr.directory.get_user"])

    def test_untagged_and_personal_fields_are_dropped(self):
        self.assertEqual(self.call(STATUS, ORDER), {"order_id": "A-1", "status": "pending"})

    def test_write_needs_confirmation_of_the_exact_arguments(self):
        approval = self.approval()
        with self.assertRaises(NeedsConfirmation):
            self.call(CREATE, {"order_id": "A-1", "amount": 4000}, approval=approval, key="k2")
        self.assertEqual(self.gw.services.writes, 0)

    def test_retried_write_happens_once(self):
        approval = self.approval()
        first = self.call(CREATE, REFUND, approval=approval, key="k1")
        again = self.call(CREATE, REFUND, approval=approval, key="k1")
        self.assertEqual(first, again)
        self.assertEqual(self.gw.services.writes, 1)

    def test_token_is_for_one_service_and_expires(self):
        token = self.gw.exchange_token(SUPPORT_REP, HELPDESK_AGENT, STATUS)
        with self.assertRaises(Refused):
            self.gw.services.call("support.tickets.get", {}, token, self.gw.clock())
        with self.assertRaises(Refused):
            self.gw.services.call(STATUS, {}, token, token.expires + 1)

    def test_no_audit_record_means_no_call(self):
        def broken(*_, **__):
            raise OSError("audit store full")
        self.gw.record = broken
        with self.assertRaises(OSError):
            self.call(STATUS, ORDER)
        self.assertEqual(self.gw.services.calls, [])

    def test_identity_provider_down_fails_closed(self):
        session = Session(NoIdentityProvider(build_registry()), SUPPORT_REP, HELPDESK_AGENT)
        with self.assertRaises(Refused):
            session.call(STATUS, ORDER)

    def test_call_budget(self):
        session = Session(self.gw, SUPPORT_REP, HELPDESK_AGENT, budget=1)
        session.call(STATUS, ORDER)
        with self.assertRaises(Refused):
            session.call(STATUS, ORDER)

    def test_evals_pass_and_rollout_controls(self):
        self.assertTrue(run_evals()["release"])
        self.assertEqual(next_ring("ring 1", False), "ring 1")
        switch_off(self.gw.registry, everything=True)
        with self.assertRaises(Refused):
            self.call(STATUS, ORDER)


if __name__ == "__main__":
    unittest.main()
