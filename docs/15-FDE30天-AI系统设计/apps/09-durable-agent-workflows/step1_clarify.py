"""Step 1, clarify: what a run is, what may be written and what must never happen."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    users: str = "Accounts payable clerks, and the controller who signs off payments"
    task: str = "Match each supplier invoice to its order and receipts, then pay, hold, ask or hand over"
    run: str = "A nightly batch of about 4,000 invoices; one invoice may stay open for days"
    never: tuple = ("pay an invoice twice", "post the same voucher twice",
                    "lose track of an invoice halfway")
    approval_above_usd: int = 25_000
    out_of_scope: tuple = ("invoices with no purchase order", "supplier bank detail changes")


REQUIREMENTS = Requirements()
