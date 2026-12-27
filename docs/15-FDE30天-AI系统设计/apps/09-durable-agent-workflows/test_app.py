import sys
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import PURCHASE_ORDERS, Journal, Systems
from step4_request_path import Crash, Worker, check_proposal
from step5_evals import crash_suite
from step6_failures import BankDetailsRejected, PaymentsDown
from step7_rollout import next_stage


class ForgetsKeys(Systems):
    """A payment platform without idempotency: every call sends money."""
    def pay(self, key, amount):
        self.payments.pop(key, None)
        return super().pay(key, amount)


def started(invoice_id, systems=None, journal=None, **kw):
    worker = Worker(journal or Journal(), systems or Systems(), **kw)
    worker.start(invoice_id)
    return worker


class WorkflowTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["steps_per_night"], 48_000)
        self.assertEqual(n["failed_steps_per_night"], 48)
        self.assertEqual(n["usd_paid_per_night"], 20_400_000)
        self.assertEqual(n["double_payments_per_month"], 19)
        self.assertEqual(n["usd_double_paid_per_month"], 112_200)

    def test_crash_after_payment_pays_once(self):
        worker = started("INV-1", crash_at=("pay", "after"))
        with self.assertRaises(Crash):
            worker.run("INV-1")
        self.assertEqual(Worker(worker.journal, worker.systems).run("INV-1"), "paid")
        self.assertEqual(len(worker.systems.sent_payments), 1)

    def test_crash_suite_passes(self):
        self.assertTrue(crash_suite()["release"])

    def test_crash_suite_catches_missing_idempotency(self):
        self.assertGreater(crash_suite(ForgetsKeys)["duplicate_writes"], 0)

    def test_resume_does_not_ask_the_model_again(self):
        first = started("INV-2", crash_at=("voucher", "before"))
        with self.assertRaises(Crash):
            first.run("INV-2")
        second = Worker(first.journal, first.systems)
        self.assertEqual(second.run("INV-2"), "paid")
        self.assertEqual((first.model_calls, second.model_calls), (1, 0))

    def test_batch_triggered_twice_starts_once(self):
        worker = started("INV-1")
        self.assertFalse(worker.start("INV-1"))

    def test_large_invoice_waits_for_a_person(self):
        worker = started("INV-4")
        self.assertEqual(worker.run("INV-4"), "waiting for approval")
        self.assertEqual(worker.systems.sent_payments, [])
        worker.approved.add("INV-4")
        self.assertEqual(worker.run("INV-4"), "paid")

    def test_order_changed_during_the_wait_is_not_paid(self):
        worker = started("INV-4")
        worker.run("INV-4")
        worker.approved.add("INV-4")
        with mock.patch.dict(PURCHASE_ORDERS, {"PO-4": (8, 32_000)}):
            self.assertEqual(worker.run("INV-4"), "with a clerk")
        self.assertEqual(worker.systems.sent_payments, [])

    def test_code_rejects_a_wrong_match(self):
        facts = dict(billed=40, unit="unit", billed_total=4000, ordered=40,
                     order_total=4000, received=25)
        self.assertEqual(check_proposal({"outcome": "match"}, facts), "clerk")

    def test_retries_then_parks(self):
        waits = []
        worker = started("INV-1", PaymentsDown(), sleep=waits.append)
        self.assertTrue(worker.run("INV-1").startswith("parked"))
        self.assertEqual(waits, [2, 4, 8, 16])

    def test_business_error_is_not_retried(self):
        worker = started("INV-1", BankDetailsRejected())
        self.assertTrue(worker.run("INV-1").startswith("parked"))
        self.assertEqual(worker.systems.attempts, 1)

    def test_pause_stops_before_writes_and_resumes(self):
        worker = started("INV-1")
        worker.paused = True
        self.assertEqual(worker.run("INV-1"), "paused")
        self.assertEqual(worker.systems.vouchers, [])
        worker.paused = False
        self.assertEqual(worker.run("INV-1"), "paid")

    def test_failed_gate_goes_back_to_shadow(self):
        self.assertEqual(next_stage("vouchers for 20 suppliers", False), "shadow")


if __name__ == "__main__":
    unittest.main()
