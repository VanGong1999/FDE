"""Step 5, evals: kill the worker at every step boundary, then count the ledger."""
from collections import Counter

from step3_data import INVOICES, Journal, Systems
from step4_request_path import Crash, Worker

BOUNDARIES = ("load_invoice", "load_order", "load_receipts", "model_proposal",
              "email_intent", "email", "voucher", "pay")
DROPPED_REPLIES = ("voucher", "pay", "email")


def one_run(invoice_id, systems, crash_at=None, drop=None):
    """Run an invoice, restarting with a fresh worker after a crash."""
    journal = Journal()
    systems.drop_reply_to = drop
    worker = Worker(journal, systems, crash_at=crash_at)
    worker.approved.add(invoice_id)
    worker.start(invoice_id)
    try:
        return worker.run(invoice_id)
    except Crash:
        replacement = Worker(journal, systems)
        replacement.approved.add(invoice_id)
        return replacement.run(invoice_id)


def crash_suite(make_systems=Systems) -> dict:
    cases = [{}] + [{"crash_at": (b, when)} for b in BOUNDARIES for when in ("before", "after")]
    cases += [{"drop": action} for action in DROPPED_REPLIES]
    runs = duplicates = lost = 0
    for invoice_id in INVOICES:
        for case in cases:
            systems = make_systems()
            status = one_run(invoice_id, systems, **case)
            runs += 1
            for ledger in (systems.vouchers, systems.sent_payments, systems.emails):
                counts = Counter(entry[0] for entry in ledger)
                duplicates += sum(n - 1 for n in counts.values())
            lost += status == "new"
    return {"runs": runs, "duplicate_writes": duplicates, "lost_invoices": lost,
            "release": duplicates == 0 and lost == 0}
