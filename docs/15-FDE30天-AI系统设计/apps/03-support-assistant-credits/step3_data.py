"""Step 3, data: the billing system of record, the credit rules table and the one write API.

Money is in cents. The bills below are made up.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    id: str
    account: str
    item: str
    cents: int
    cycle: str
    area: str = "north"


LINES = [
    Line("L1", "ACC-1", "roaming day pass", 850, "2026-11"),
    Line("L2", "ACC-1", "roaming day pass", 850, "2026-11"),     # charged twice
    Line("L3", "ACC-2", "sports add-on", 2000, "2026-11"),
    Line("L4", "ACC-2", "sports add-on", 2000, "2026-11"),
    Line("L5", "ACC-2", "movie add-on", 2000, "2026-11"),
    Line("L6", "ACC-2", "movie add-on", 2000, "2026-11"),
    Line("L7", "ACC-3", "handset instalment", 6000, "2026-11"),
    Line("L8", "ACC-3", "handset instalment", 6000, "2026-11"),
    Line("L9", "ACC-4", "business line rental", 20000, "2026-11"),
    Line("L10", "ACC-4", "business line rental", 20000, "2026-11"),
    Line("L11", "ACC-5", "monthly plan", 3000, "2026-11", area="south"),
]
OUTAGES = {("south", "2026-11"): 3}       # (area, cycle) -> days without service


class BillingTimeout(Exception):
    pass


class BillingDown(Exception):
    pass


class Billing:
    """The system of record. `apply_credit` is the only way money moves."""

    def __init__(self):
        self.lines = {line.id: line for line in LINES}
        self.credits = []              # every credit that really happened
        self.fail = None               # None, "down" or "timeout_after_write"

    def bill(self, account: str) -> list:
        if self.fail == "down":
            raise BillingDown()
        return [line for line in self.lines.values() if line.account == account]

    def find_credit(self, key: str):
        if self.fail == "down":
            raise BillingDown()
        return next((c for c in self.credits if c["key"] == key), None)

    def apply_credit(self, key, account, line_id, cents):
        if self.fail == "down":
            raise BillingDown()
        self.credits.append({"key": key, "account": account, "line": line_id, "cents": cents})
        if self.fail == "timeout_after_write":
            self.fail = None
            raise BillingTimeout()     # the money moved, but the caller doesn't know


def duplicate_charge(billing, line):
    """Evidence: an earlier identical line in the same cycle. Only the later copy is creditable."""
    earlier = [x for x in billing.bill(line.account)
               if (x.item, x.cents, x.cycle) == (line.item, line.cents, line.cycle)
               and int(x.id[1:]) < int(line.id[1:])]
    return line.cents if earlier else None


def outage_credit(billing, line):
    """Evidence: the outage feed covers this area and cycle. Amount is pro-rata."""
    days = OUTAGES.get((line.area, line.cycle))
    return line.cents * days // 30 if days and line.item == "monthly plan" else None


# reason code -> rule that returns the amount in cents, or None if there is no evidence
RULES = {"duplicate_charge": duplicate_charge, "outage": outage_credit}


def dollars(cents: int) -> str:
    return f"${cents / 100:,.2f}"
