#!/usr/bin/env python3
"""Recipe 09: an invoice agent that survives crashes without paying twice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import INVOICES, Journal, Systems, key_for
from step4_request_path import Crash, Worker
from step5_evals import crash_suite
from step6_failures import BankDetailsRejected
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task: ", REQUIREMENTS.task)
    print("Never:", "; ".join(REQUIREMENTS.never))

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:32} {value:,}")

    title(3, "Data")
    print("Idempotency key for paying INV-1:", key_for("INV-1", "pay"))

    title(4, "Request path")
    journal, systems = Journal(), Systems()
    worker = Worker(journal, systems, crash_at=("pay", "after"))
    worker.start("INV-1")
    try:
        worker.run("INV-1")
    except Crash:
        print("INV-1: worker died after the payment call, before saving the result")
    print("INV-1 resumed on a new worker:", Worker(journal, systems).run("INV-1"))
    print("Payments that left:", systems.sent_payments)
    worker = Worker(journal, systems)
    for invoice_id in INVOICES:
        if worker.start(invoice_id):
            print(f"{invoice_id}: {worker.run(invoice_id)}")
    worker.approved.add("INV-4")
    print("INV-4 after approval:", worker.run("INV-4"))

    title(5, "Evals")
    results = crash_suite()
    print(results)

    title(6, "Failure modes")
    broken = Worker(Journal(), BankDetailsRejected())
    broken.start("INV-1")
    print("INV-1:", broken.run("INV-1"), "| voucher kept:", len(broken.systems.vouchers) == 1)

    title(7, "Rollout")
    passed = gate(results, wrong_match_rate=0.003)
    print("Gate passed:", passed, "-> next:", next_stage("shadow", passed))


if __name__ == "__main__":
    main()
