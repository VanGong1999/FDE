"""Step 6, failure modes: an outage, and a payment that can never go through."""
from step3_data import BusinessError, Systems, Timeout


class PaymentsDown(Systems):
    def __init__(self):
        super().__init__()
        self.attempts = 0

    def pay(self, key, amount):
        self.attempts += 1
        raise Timeout("503 from the payment platform")


class BankDetailsRejected(Systems):
    """Permanent failure after the voucher: approved and unpaid, so a clerk takes it."""
    def __init__(self):
        super().__init__()
        self.attempts = 0

    def pay(self, key, amount):
        self.attempts += 1
        raise BusinessError("supplier bank details rejected")
