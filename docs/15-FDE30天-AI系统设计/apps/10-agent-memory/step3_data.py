"""Step 3, data: three scopes, one record shape, and a stand-in CRM.

Facts have a key, so a new value replaces the old one instead of piling up.
The scope id is part of every query, so one account's rows cannot come back for another.
"""
import json
import sqlite3

LIFETIME_DAYS = {"deal": 90, "fact": 365, "episode": 180, "preference": None}

# The CRM is the system of record: who may open an account, its contacts, its own fields.
CRM = {
    "acct-acme": {"name": "Acme", "domain": "acme.test", "team": {"riya"},
                  "contacts": ("Dana",), "fields": {"stage": "proposal", "amount": "90K"}},
    "acct-globex": {"name": "Globex", "domain": "globex.test", "team": {"riya", "omar"},
                    "contacts": ("Hank",), "fields": {"stage": "discovery", "amount": "40K"}},
}


def can_open(rep: str, account_id: str, crm=CRM) -> bool:
    return rep in crm[account_id]["team"]


def named_account(text: str, crm=CRM):
    """The account a sentence mentions, by company or contact name, or None."""
    for account_id, account in crm.items():
        for name in (account["name"], *account["contacts"]):
            if name.lower() in text.lower():
                return account_id
    return None


class MemoryStore:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.row_factory = sqlite3.Row
        self.db.execute(
            "CREATE TABLE memory (id INTEGER PRIMARY KEY, scope TEXT, scope_id TEXT, key TEXT,"
            " value TEXT, kind TEXT, source TEXT, created INT, expires INT,"
            " status TEXT, version TEXT)")

    def write(self, scope, scope_id, key, value, kind, source, today, version="v1") -> int:
        """Replace by key: the old value is marked superseded, never loaded again."""
        days = LIFETIME_DAYS[kind]
        with self.db:
            self.db.execute("UPDATE memory SET status='superseded' WHERE scope=? AND scope_id=?"
                            " AND key=? AND status='active'", (scope, scope_id, key))
            return self.db.execute(
                "INSERT INTO memory VALUES (NULL,?,?,?,?,?,?,?,?,'active',?)",
                (scope, scope_id, key, value, kind, source, today,
                 today + days if days else None, version)).lastrowid

    def active(self, scope, scope_id, today) -> list:
        rows = self.db.execute(
            "SELECT * FROM memory WHERE scope=? AND scope_id=? AND status='active'"
            " AND (expires IS NULL OR expires > ?) ORDER BY id", (scope, scope_id, today))
        return [dict(r) for r in rows]

    def delete(self, memory_id):
        """Erase the row. A real system also reaches caches, traces and backups."""
        with self.db:
            self.db.execute("DELETE FROM memory WHERE id=?", (memory_id,))

    def delete_person(self, name) -> int:
        with self.db:
            return self.db.execute("DELETE FROM memory WHERE value LIKE ?",
                                   (f"%{name}%",)).rowcount

    def purge_version(self, version) -> int:
        """Undo a bad extractor release."""
        with self.db:
            return self.db.execute("DELETE FROM memory WHERE version=?", (version,)).rowcount

    def dump(self) -> str:
        return json.dumps([dict(r) for r in self.db.execute("SELECT * FROM memory")])
