import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step4_request_path import RefundDesk, Refused
from step5_evals import order, routing_suite, run_evals, undo_drill
from step6_failures import cancel_all_held, overdue
from step7_rollout import gate, review_pays


class RefundTest(unittest.TestCase):
    def setUp(self):
        self.desk = RefundDesk([order(1), order(2, captured=300)])

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["refunds_per_day"], 6_000)
        self.assertEqual(n["usd_refunded_per_day"], 1_224_000)
        self.assertEqual(n["approvals_team_can_do"], 720)
        self.assertEqual(n["approvals_if_all_over_100"], 1_920)
        self.assertEqual(n["approvals_designed"], 552)
        self.assertEqual(n["percent_of_capacity"], 77)

    def test_large_refund_needs_two_people_one_from_finance(self):
        r = self.desk.propose("O1", 3_000, hour=0)
        self.assertEqual(self.desk.release(r.id, hour=99), "awaiting approval")
        with self.assertRaises(Refused):                  # the agent cannot approve
            self.desk.approve(r.id, "ai-agent", "finance", hour=1)
        self.desk.approve(r.id, "maya", "manager", hour=1)
        for who, role in (("maya", "finance"), ("noor", "manager")):
            with self.assertRaises(Refused):
                self.desk.approve(r.id, who, role, hour=1)
        self.desk.approve(r.id, "fay", "finance", hour=1)
        self.assertEqual(self.desk.release(r.id, hour=2), "released")

    def test_approval_is_void_if_the_facts_change(self):
        r = self.desk.propose("O1", 1_800, hour=0)
        self.desk.approve(r.id, "maya", "manager", hour=1)
        self.desk.propose("O1", 600, hour=2)              # someone else refunds meanwhile
        self.assertEqual(self.desk.release(r.id, hour=3), "awaiting approval")
        self.assertNotIn(f"{r.id}:release", self.desk.payments.sent)

    def test_approval_expires(self):
        r = self.desk.propose("O1", 900, hour=0)
        self.desk.approve(r.id, "maya", "manager", hour=1)
        self.assertEqual(self.desk.release(r.id, hour=30), "awaiting approval")

    def test_hold_waits_and_can_be_cancelled(self):
        r = self.desk.propose("O2", 300, hour=0)
        self.assertEqual(self.desk.release(r.id, hour=3), "held")
        self.assertEqual(self.desk.undo(r.id, hour=3), "cancelled")
        self.assertEqual(self.desk.release(r.id, hour=9), "cancelled")
        self.assertEqual(self.desk.payments.sent, {})

    def test_retried_release_pays_once(self):
        r = self.desk.propose("O2", 300, hour=0)
        self.desk.release(r.id, hour=4)
        self.desk.release(r.id, hour=4)
        self.assertEqual(self.desk.ledger.net_out(r.id), 300)

    def test_cannot_refund_more_than_was_paid(self):
        self.desk.propose("O2", 300, hour=0)
        with self.assertRaises(Refused):
            self.desk.propose("O2", 1, hour=0)

    def test_ledger_cannot_be_edited(self):
        self.desk.propose("O1", 50, hour=0)
        for sql in ("UPDATE ledger SET money_out=0", "DELETE FROM ledger"):
            with self.assertRaises(sqlite3.IntegrityError):
                self.desk.ledger.db.execute(sql)

    def test_routing_and_all_nine_undo_paths(self):
        self.assertEqual(routing_suite(), 0)
        self.assertEqual(undo_drill(), 9)

    def test_routing_suite_catches_missing_running_total(self):
        class NoRunningTotal(RefundDesk):
            def unreviewed_total(self, order, hour):
                return 0
        self.assertGreater(routing_suite(NoRunningTotal), 0)

    def test_unspent_store_credit_is_taken_back(self):
        desk = RefundDesk([order(1, "credit")])
        r = desk.propose("O1", 80, hour=0)                 # reversible and small: automatic
        desk.credit_spent[r.id] = 30
        self.assertEqual(desk.undo(r.id, hour=1), "in recovery")
        self.assertEqual(desk.ledger.net_out(r.id), 30)

    def test_pause_holds_and_bulk_cancel_needs_two(self):
        r = self.desk.propose("O2", 300, hour=0)
        self.desk.paused = True
        self.assertEqual(self.desk.release(r.id, hour=9), "held")
        with self.assertRaises(PermissionError):
            cancel_all_held(self.desk, 41, {"ana"}, hour=9)
        self.assertEqual(cancel_all_held(self.desk, 41, {"ana", "bo"}, hour=9), [r.id])

    def test_timeout_never_approves(self):
        r = self.desk.propose("O1", 900, hour=0)
        self.assertEqual(overdue(self.desk, hour=48), [r.id])
        self.assertEqual(self.desk.release(r.id, hour=48), "awaiting approval")

    def test_rollout_needs_every_owner(self):
        self.assertFalse(gate(run_evals(), 1.0, signed={"finance", "risk"}))
        self.assertFalse(review_pays(0.003, 333))
        self.assertTrue(review_pays(0.02, 900))


if __name__ == "__main__":
    unittest.main()
