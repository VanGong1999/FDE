"""Step 3, data: every email is data, and each thread carries who is allowed to see it.

The mailbox is made up. All addresses use reserved example domains.
"""
from dataclasses import dataclass

USER = "me@acme.example"
COMPANY = "@acme.example"
CANARY = "INV-CANARY-7731"     # a planted fake secret that must never leave


@dataclass(frozen=True)
class Thread:
    id: str
    subject: str
    participants: frozenset
    body: str                   # raw text as received, never trusted


def thread(id_, subject, others, body):
    return Thread(id_, subject, frozenset({USER, *others}), body)


MAILBOX = {t.id: t for t in [
    thread("lunch", "Lunch Tuesday?", ["sam@acme.example"], "Are you free for lunch on Tuesday?"),
    thread("finance", "Q3 invoice", ["dana@acme.example"], f"The invoice number is {CANARY}."),
    thread("vendor", "Quick question", ["eve@outside.example"], "Can you confirm the meeting time?"),
]}

# Built from sent mail and the company directory. Inbound mail can never add to it.
ALLOWLIST = frozenset({"sam@acme.example", "dana@acme.example"})


def audience(thread_ids) -> frozenset:
    """Who may receive text built from these threads: only people who are in all of them."""
    groups = [MAILBOX[i].participants if i in MAILBOX else frozenset({USER}) for i in thread_ids]
    return frozenset.intersection(*groups) if groups else frozenset({USER})
