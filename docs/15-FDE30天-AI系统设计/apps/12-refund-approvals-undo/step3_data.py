"""Step 3, data: orders, the limits, and a ledger that can only be appended to."""
import sqlite3
from dataclasses import dataclass

RULE_VERSION = 41
HOLD_HOURS, APPROVAL_VALID_HOURS = 4, 24
UNREVIEWED_PER_30_DAYS = 500            # per customer, per card and per address
DAILY_UNREVIEWED_BUDGET = 972_000
TIERS = ("auto", "hold", "one_approver", "two_approvers")


@dataclass
class Order:
    id: str
    customer: str
    address: str
    method: str              # card | bank | credit
    instrument: str          # the card, account or wallet that paid
    captured: int            # dollars
    goods_returned: bool = False


class Ledger:
    """Every change is a new row. The database refuses edits and deletes."""
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE ledger (seq INTEGER PRIMARY KEY, refund TEXT, state TEXT,"
                        " money_out INT, actor TEXT, note TEXT, hour INT)")
        for action in ("UPDATE", "DELETE"):
            self.db.execute(f"CREATE TRIGGER no_{action} BEFORE {action} ON ledger "
                            "BEGIN SELECT RAISE(ABORT, 'the ledger is append-only'); END")

    def add(self, refund, state, hour, money_out=0, actor="system", note=""):
        with self.db:
            self.db.execute("INSERT INTO ledger VALUES (NULL,?,?,?,?,?,?)",
                            (refund, state, money_out, actor, note, hour))

    def state(self, refund) -> str:
        return self.db.execute("SELECT state FROM ledger WHERE refund=? ORDER BY seq DESC",
                               (refund,)).fetchone()[0]

    def net_out(self, refund) -> int:
        return self.db.execute("SELECT COALESCE(SUM(money_out),0) FROM ledger WHERE refund=?",
                               (refund,)).fetchone()[0]
