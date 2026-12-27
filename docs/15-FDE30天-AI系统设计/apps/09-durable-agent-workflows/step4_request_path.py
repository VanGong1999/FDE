"""Step 4, request path: one durable workflow per invoice.

    load ─► rule match ──fail──► model proposes (recorded) ─► code checks it
                │                                                │
                └──────────► voucher ─► payment ─► email  ◄──────┘
    Every step's result is journaled, so a resumed run skips what already finished.
"""
import json

from common.llm import complete
from step1_clarify import REQUIREMENTS
from step3_data import (INVOICES, PURCHASE_ORDERS, RECEIPTS, UNITS_PER_CASE,
                        BusinessError, Timeout, key_for)

MAX_TRIES = 5


class Crash(Exception):
    """The worker process died."""


class Parked(Exception):
    """Needs a clerk. The journal goes with it."""


class Worker:
    def __init__(self, journal, systems, sleep=lambda seconds: None, crash_at=None):
        self.journal, self.systems, self.sleep = journal, systems, sleep
        self.crash_at = crash_at          # (step name, "before" | "after") for crash tests
        self.approved, self.paused = set(), False
        self.model_calls = 0

    def step(self, run, name, action):
        """Run `action` at least once, and never again after its result is saved."""
        done, result = self.journal.get(run, name)
        if done:
            return result
        if self.crash_at == (name, "before"):
            raise Crash(name)
        for attempt in range(1, MAX_TRIES + 1):
            try:
                result = action()
                break
            except Timeout:
                if attempt == MAX_TRIES:
                    raise Parked(f"{name} failed {MAX_TRIES} times")
                self.sleep(2 ** attempt)              # 2, 4, 8, 16 (add jitter in production)
            except BusinessError as error:
                raise Parked(str(error))              # not retried
        if self.crash_at == (name, "after"):
            raise Crash(name)                         # the call happened, the result is lost
        self.journal.save(run, name, result)
        return result

    def start(self, invoice_id) -> bool:
        """A batch triggered twice starts nothing the second time."""
        return self.journal.create_run(invoice_id)

    def run(self, invoice_id) -> str:
        try:
            status = self._workflow(invoice_id)
        except Parked as reason:
            status = f"parked: {reason}"
        self.journal.set_status(invoice_id, status)
        return status

    def _workflow(self, run) -> str:
        supplier, po_id, qty, unit, total = self.step(run, "load_invoice",
                                                      lambda: list(INVOICES[run]))
        ordered, po_total = self.step(run, "load_order", lambda: list(PURCHASE_ORDERS[po_id]))
        received = self.step(run, "load_receipts", lambda: RECEIPTS[po_id])

        if unit == "unit" and qty == ordered == received and total == po_total:
            outcome = "match"                          # clean invoice: no model call
        else:
            facts = dict(billed=qty, unit=unit, billed_total=total, ordered=ordered,
                         order_total=po_total, received=received)
            proposal = self.step(run, "model_proposal", lambda: self.propose(facts))
            outcome = check_proposal(proposal, facts)

        if outcome == "clerk":
            return "with a clerk"
        if outcome == "ask_supplier":
            self.send_once(run, supplier, "Part of this order has not arrived. Please confirm.")
            return "waiting on supplier"
        if po_total > REQUIREMENTS.approval_above_usd and run not in self.approved:
            return "waiting for approval"              # nothing held open; run again later
        if self.paused:
            return "paused"                            # stops before a write, journal intact
        if list(PURCHASE_ORDERS[po_id]) != [ordered, po_total]:
            return "with a clerk"                      # read again: the order changed while waiting

        # The amount comes from the order, never from the model. Most reversible write first.
        self.step(run, "voucher", lambda: self.systems.post_voucher(key_for(run, "voucher"),
                                                                    po_total))
        self.step(run, "pay", lambda: self.systems.pay(key_for(run, "pay"), po_total))
        self.send_once(run, supplier, "Your invoice is approved for payment.")
        return "paid"

    def send_once(self, run, supplier, text):
        """For a write with no key: record the intent first and send at most once."""
        sent, _ = self.journal.get(run, "email_result")
        intended, _ = self.journal.get(run, "email_intent")
        if sent or intended:
            return                                     # if unsure, a person checks; no resend
        self.step(run, "email_intent", lambda: text)
        if self.crash_at == ("email", "before"):
            raise Crash("email")
        try:
            self.systems.send_email(supplier, text)
        except Timeout:
            return
        if self.crash_at == ("email", "after"):
            raise Crash("email")
        self.journal.save(run, "email_result", "sent")

    def propose(self, facts) -> dict:
        self.model_calls += 1
        reply = complete(
            json.dumps(facts),
            system='Propose how to handle this invoice. Reply with JSON only: '
                   '{"outcome": "match" | "ask_supplier" | "clerk", "reason": "..."}',
            offline=offline_model)
        try:
            return json.loads(reply)
        except ValueError:
            return {"outcome": "clerk", "reason": "unreadable reply"}


def offline_model(prompt: str) -> str:
    """Stand-in for the model."""
    f = json.loads(prompt)
    units = f["billed"] * (UNITS_PER_CASE if f["unit"] == "case" else 1)
    if f["received"] < units:
        return json.dumps({"outcome": "ask_supplier", "reason": "short delivery"})
    return json.dumps({"outcome": "match", "reason": "quantities agree after conversion"})


def check_proposal(proposal: dict, facts: dict) -> str:
    """The model proposes; code decides whether a match is allowed."""
    outcome = proposal.get("outcome")
    if outcome == "ask_supplier":
        return outcome
    units = facts["billed"] * (UNITS_PER_CASE if facts["unit"] == "case" else 1)
    agrees = (units == facts["ordered"] <= facts["received"]
              and abs(facts["billed_total"] - facts["order_total"]) <= 0.02 * facts["order_total"])
    return "match" if outcome == "match" and agrees else "clerk"
