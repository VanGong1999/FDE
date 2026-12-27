"""Step 3, data: the outside systems, the run journal and the idempotency key.

The key names the business action (invoice id plus step), so every attempt at the
same action carries the same key.
"""
import json
import sqlite3

INVOICES = {   # id: (supplier, purchase order, quantity billed, unit, total in dollars)
    "INV-1": ("Acme", "PO-1", 100, "unit", 6_000),
    "INV-2": ("Birch", "PO-2", 5, "case", 3_000),       # billed in cases, ordered in units
    "INV-3": ("Cedar", "PO-3", 40, "unit", 4_000),      # only part of it has arrived
    "INV-4": ("Dune", "PO-4", 10, "unit", 40_000),      # large: needs a person's approval
}
PURCHASE_ORDERS = {"PO-1": (100, 6_000), "PO-2": (60, 3_000),      # id: (units, total)
                   "PO-3": (40, 4_000), "PO-4": (10, 40_000)}
RECEIPTS = {"PO-1": 100, "PO-2": 60, "PO-3": 25, "PO-4": 10}       # units received
UNITS_PER_CASE = 12


def key_for(invoice_id: str, action: str) -> str:
    return f"{invoice_id}:{action}"


class Timeout(Exception):
    """Transient: we do not know whether the call arrived."""


class BusinessError(Exception):
    """Permanent: retrying will not change the answer."""


class Systems:
    """Fake ERP, warehouse, payment platform and mail. They record every write."""
    def __init__(self):
        self.vouchers = []          # (reference, amount)
        self.payments = {}          # idempotency key -> (payment id, amount)
        self.sent_payments = []     # every payment that really left
        self.emails = []
        self.drop_reply_to = None   # action whose next reply gets lost after the write lands

    def _maybe_drop(self, action):
        if self.drop_reply_to == action:
            self.drop_reply_to = None
            raise Timeout(f"{action}: no reply")

    def post_voucher(self, reference, amount):
        """The ERP has no idempotency key, so look the reference up before posting."""
        if not any(ref == reference for ref, _ in self.vouchers):
            self.vouchers.append((reference, amount))
        self._maybe_drop("voucher")
        return reference

    def pay(self, key, amount):
        """The payment platform remembers keys: a repeat returns the first result."""
        if key not in self.payments:
            self.sent_payments.append((key, amount))
            self.payments[key] = (f"PAY-{len(self.sent_payments)}", amount)
        elif self.payments[key][1] != amount:
            raise BusinessError("same key, different amount")
        self._maybe_drop("pay")
        return self.payments[key][0]

    def send_email(self, supplier, text):
        """No key and no way to look it up."""
        self.emails.append((supplier, text))
        self._maybe_drop("email")
        return "sent"


class Journal:
    """What each finished step returned, plus each run's status. Durable in real life."""
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS steps "
                        "(run TEXT, name TEXT, result TEXT, PRIMARY KEY (run, name))")
        self.db.execute("CREATE TABLE IF NOT EXISTS runs (run TEXT PRIMARY KEY, status TEXT)")

    def get(self, run, name):
        row = self.db.execute("SELECT result FROM steps WHERE run=? AND name=?",
                              (run, name)).fetchone()
        return (True, json.loads(row[0])) if row else (False, None)

    def save(self, run, name, result):
        with self.db:
            self.db.execute("INSERT INTO steps VALUES (?,?,?)", (run, name, json.dumps(result)))

    def create_run(self, run) -> bool:
        """False if a run with this id already exists."""
        with self.db:
            cursor = self.db.execute("INSERT OR IGNORE INTO runs VALUES (?, 'new')", (run,))
        return cursor.rowcount == 1

    def set_status(self, run, status):
        with self.db:
            self.db.execute("UPDATE runs SET status=? WHERE run=?", (status, run))

    def status(self, run):
        return self.db.execute("SELECT status FROM runs WHERE run=?", (run,)).fetchone()[0]
