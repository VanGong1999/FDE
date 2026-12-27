"""Step 6, failure modes: the store is down, and a contact leaves the customer."""
from step4_request_path import Context, load_memory, remember


class Copilot:
    def __init__(self, store):
        self.store, self.pending = store, []
        self.up = True

    def load(self, rep, recipients, today) -> Context:
        if not self.up:
            return Context("", "", "Working without memory right now.")
        return load_memory(self.store, rep, recipients, today)

    def save(self, *write):
        if not self.up:
            self.pending.append(write)        # replayed later
            return []
        return remember(self.store, *write)

    def recover(self) -> int:
        self.up = True
        waiting, self.pending = self.pending, []
        return sum(len(self.save(*w)) for w in waiting)


def contact_left(store, account_id, contact, today) -> int:
    """A CRM event: retire every note about someone who no longer works there."""
    stale = [r for r in store.active("account", account_id, today) if contact in r["value"]]
    for row in stale:
        with store.db:
            store.db.execute("UPDATE memory SET status='superseded' WHERE id=?", (row["id"],))
    return len(stale)
