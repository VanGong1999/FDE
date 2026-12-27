"""Step 4, request path: the life of one refund.

    agent proposes ─► policy (code) picks a tier ─┬─ auto ───────────────► release
                                                  ├─ hold 4h ────────────► release
                                                  └─ 1 or 2 approvers ───► release
    undo: cancel before release; take back credit or open a recovery case after it.
"""
import hashlib
from dataclasses import dataclass, field

from common.llm import complete
from step1_clarify import AGENT, APPROVAL_LIMIT, MAX_REFUND
from step3_data import (APPROVAL_VALID_HOURS, DAILY_UNREVIEWED_BUDGET, HOLD_HOURS, RULE_VERSION,
                        TIERS, UNREVIEWED_PER_30_DAYS, Ledger)

REASONS = ("damaged", "not_arrived", "changed_mind")


class Refused(Exception):
    pass


@dataclass
class Refund:
    id: str
    order: str
    amount: int
    tier: str
    created: int                                    # hour
    approvers: list = field(default_factory=list)   # (person, role)
    approved_hash: str = ""
    approved_at: int = 0


class Payments:
    """Fake payment system that remembers idempotency keys."""
    def __init__(self):
        self.sent = {}

    def send(self, key, amount):
        self.sent.setdefault(key, amount)


def reason_from_chat(message: str) -> str:
    """The model's only job: read the complaint. It never supplies an amount or a tier."""
    reply = complete(message, system=f"Reply with one reason code: {', '.join(REASONS)}.",
                     offline=lambda p: "damaged" if "broke" in p.lower() else "changed_mind")
    return reply.strip() if reply.strip() in REASONS else "changed_mind"


class RefundDesk:
    def __init__(self, orders):
        self.orders = {o.id: o for o in orders}
        self.ledger, self.payments = Ledger(), Payments()
        self.refunds = {}
        self.paused = False
        self.frozen = set()                         # customers under recovery
        self.credit_spent = {}                      # refund id -> store credit already used

    def balance(self, order_id, excluding="") -> int:
        """Captured minus every other refund that is still alive on this order."""
        used = sum(r.amount for r in self.refunds.values()
                   if r.order == order_id and r.id != excluding
                   and self.ledger.state(r.id) != "cancelled")
        return self.orders[order_id].captured - used

    def unreviewed_total(self, order, hour) -> int:
        """Recent unreviewed refunds sharing this customer, card or address."""
        total = 0
        for r in self.refunds.values():
            other = self.orders[r.order]
            linked = (other.customer == order.customer or other.instrument == order.instrument
                      or other.address == order.address)
            if (linked and r.tier in ("auto", "hold") and hour - r.created < 30 * 24
                    and self.ledger.state(r.id) != "cancelled"):
                total += r.amount
        return total

    def tier_for(self, order, amount, hour) -> str:
        if amount > 2_000:
            tier = "two_approvers"
        elif amount > 500:
            tier = "hold" if order.goods_returned else "one_approver"
        else:
            tier = "hold" if amount > 100 else "auto"
        if order.method == "credit":                # reversible, so one step down
            tier = TIERS[max(TIERS.index(tier) - 1, 0)]
        over_limit = self.unreviewed_total(order, hour) + amount > UNREVIEWED_PER_30_DAYS
        if tier in ("auto", "hold") and over_limit and not order.goods_returned:
            tier = "one_approver"                   # splitting a claim does not help
        return tier

    def propose(self, order_id, amount, hour, destination=None) -> Refund:
        order = self.orders[order_id]
        if destination not in (None, order.instrument):
            raise Refused("refunds go only to the original payment method")
        if amount > MAX_REFUND:
            raise Refused("over $5,000: a person handles this outside the agent")
        if not 0 < amount <= self.balance(order_id):
            raise Refused("more than is left on this order")
        refund = Refund(f"R{len(self.refunds) + 1}", order_id, amount,
                        self.tier_for(order, amount, hour), hour)
        self.refunds[refund.id] = refund
        state = {"auto": "approved", "hold": "held"}.get(refund.tier, "awaiting approval")
        self.ledger.add(refund.id, state, hour, actor=AGENT, note=f"rule v{RULE_VERSION}")
        if refund.tier == "auto":
            self.release(refund.id, hour)
        return refund

    def fingerprint(self, r) -> str:
        """Everything the approver agreed to, including the balance at that moment."""
        facts = (r.order, r.amount, self.orders[r.order].instrument, RULE_VERSION,
                 self.balance(r.order, excluding=r.id))
        return hashlib.sha256(repr(facts).encode()).hexdigest()

    def approve(self, refund_id, person, role, hour):
        r = self.refunds[refund_id]
        if self.ledger.state(refund_id) != "awaiting approval":
            raise Refused("not waiting for approval")
        if person == AGENT or any(person == p for p, _ in r.approvers):
            raise Refused("the maker cannot check, and one person counts once")
        needed = 2 if r.tier == "two_approvers" else 1
        if needed == 1 and APPROVAL_LIMIT.get(role, 0) < r.amount:
            raise Refused(f"a {role} cannot approve ${r.amount}")
        if needed == 2 and r.approvers and "finance" not in (role, r.approvers[0][1]):
            raise Refused("one of the two must be from finance")
        r.approvers.append((person, role))
        self.ledger.add(refund_id, "awaiting approval", hour, actor=person, note="approved")
        if len(r.approvers) == needed:
            r.approved_hash, r.approved_at = self.fingerprint(r), hour
            self.ledger.add(refund_id, "approved", hour)

    def release(self, refund_id, hour) -> str:
        r = self.refunds[refund_id]
        order = self.orders[r.order]
        state = self.ledger.state(refund_id)
        if state == "released":
            return state                            # a retry does nothing new
        if self.paused or order.customer in self.frozen:
            return state                            # held, not rejected
        if state == "held":
            if hour < r.created + HOLD_HOURS:
                return state
        elif state != "approved":
            return state                            # silence never counts as a yes
        if r.tier in ("one_approver", "two_approvers"):
            if (hour - r.approved_at > APPROVAL_VALID_HOURS
                    or self.fingerprint(r) != r.approved_hash):
                r.approvers.clear()
                self.ledger.add(refund_id, "awaiting approval", hour, note="approval void")
                return "awaiting approval"
        elif self.released_unreviewed(hour) + r.amount > DAILY_UNREVIEWED_BUDGET:
            self.paused = True
            return state
        if r.amount > self.balance(r.order, excluding=r.id):
            return state
        self.payments.send(f"{r.id}:release", r.amount)
        self.ledger.add(refund_id, "released", hour, money_out=r.amount)
        return "released"

    def released_unreviewed(self, hour) -> int:
        return sum(r.amount for r in self.refunds.values()
                   if r.tier in ("auto", "hold") and hour - r.created < 24
                   and self.ledger.state(r.id) == "released")

    def undo(self, refund_id, hour) -> str:
        r = self.refunds[refund_id]
        order = self.orders[r.order]
        state = self.ledger.state(refund_id)
        if state in ("held", "awaiting approval", "approved"):
            self.ledger.add(refund_id, "cancelled", hour)
            return "cancelled"
        if state not in ("released", "settled"):
            raise Refused(f"nothing to undo from {state}")
        unspent = r.amount - self.credit_spent.get(r.id, 0) if order.method == "credit" else 0
        if unspent:                                 # a new, opposite entry; nothing is edited
            self.ledger.add(refund_id, "cancelled", hour, money_out=-unspent)
        if unspent < r.amount:
            self.frozen.add(order.customer)
            self.ledger.add(refund_id, "in recovery", hour,
                            note=f"recover ${r.amount - unspent}")
            return "in recovery"
        return "cancelled"
