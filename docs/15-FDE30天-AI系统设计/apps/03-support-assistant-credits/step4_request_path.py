"""Step 4, request path: the model suggests a credit, code decides whether it happens.

    message ─► router ─► agent ─► propose_credit(line, reason)
                                        │  tool gateway adds the account from the session
                                        ▼
                  policy engine (evidence, amount, limits) ─► ledger ─► billing API
                          │ needs approval / refused
                          ▼
                   handoff to a person, with context
"""
import json
import re
import sqlite3
from dataclasses import dataclass

from common.llm import complete
from step1_clarify import needs_a_person
from step3_data import RULES, BillingTimeout, dollars

# Only the dispute route can reach the money.
TOOLS_BY_ROUTE = {"explain_bill": ("read_bill",), "dispute": ("read_bill", "propose_credit"),
                  "payments": ("open_payment_form",), "other": ()}


@dataclass
class Settings:
    auto_limit: int = 25_00
    account_limit_90_days: int = 25_00
    daily_budget: int = 150_000_00
    human_limit: int = 100_00
    writes_on: bool = True            # separate off switch for the write tools


@dataclass
class Decision:
    status: str                       # approved, needs_approval or refused
    cents: int = 0
    why: str = ""


class Ledger:
    """Our record of every credit. The key is UNIQUE, so one credit can exist only once."""

    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE actions(key TEXT PRIMARY KEY, account TEXT, cents INT, state TEXT)")

    def get(self, key):
        return self.db.execute("SELECT cents, state FROM actions WHERE key=?", (key,)).fetchone()

    def start(self, key, account, cents):
        self.db.execute("INSERT OR IGNORE INTO actions VALUES (?,?,?,'pending')", (key, account, cents))

    def confirm(self, key):
        self.db.execute("UPDATE actions SET state='executed' WHERE key=?", (key,))

    def total(self, account=None) -> int:
        # The demo ledger is new, so everything in it is inside today and the last 90 days.
        sql, args = "SELECT COALESCE(SUM(cents),0) FROM actions", ()
        if account:
            sql, args = sql + " WHERE account=?", (account,)
        return self.db.execute(sql, args).fetchone()[0]


def decide(billing, ledger, settings, account, line_id, reason) -> Decision:
    """The policy engine. It never reads the conversation, only the reason code and the records."""
    line = billing.lines.get(line_id)
    if line is None or line.account != account:
        return Decision("refused", why="that line is not on this account")
    rule = RULES.get(reason)
    cents = rule(billing, line) if rule else None
    if not cents:
        return Decision("refused", why="no rule or no evidence in the billing system")
    if cents > settings.human_limit:
        return Decision("refused", cents, "over the limit for a prepared approval")
    if not settings.writes_on:
        return Decision("needs_approval", cents, "automatic credits are switched off")
    if cents > settings.auto_limit:
        return Decision("needs_approval", cents, "over the per-credit limit")
    if ledger.total(account) + cents > settings.account_limit_90_days:
        return Decision("needs_approval", cents, "over the per-account 90 day limit")
    if ledger.total() + cents > settings.daily_budget:
        return Decision("needs_approval", cents, "daily budget used up")
    return Decision("approved", cents)


def execute_once(billing, ledger, key, account, line_id, cents):
    """Write to the ledger, then call billing. Look the credit up before any retry."""
    ledger.start(key, account, cents)
    for _ in range(2):
        if billing.find_credit(key):
            ledger.confirm(key)
            return True
        try:
            billing.apply_credit(key, account, line_id, cents)
        except BillingTimeout:
            continue                  # unknown outcome: loop back and look it up
        ledger.confirm(key)
        return True
    return False


class ToolGateway:
    def __init__(self, billing, ledger, settings):
        self.billing, self.ledger, self.settings = billing, ledger, settings

    def propose_credit(self, session_account, line_id, reason) -> Decision:
        """The model's only write tool. It takes no account and no amount."""
        key = f"{session_account}:{line_id}:{reason}"
        done = self.ledger.get(key)
        if done and done[1] == "executed":
            return Decision("already_done", done[0])
        decision = decide(self.billing, self.ledger, self.settings, session_account, line_id, reason)
        if done or decision.status == "approved":       # `done` here means pending: finish it
            cents = done[0] if done else decision.cents
            if execute_once(self.billing, self.ledger, key, session_account, line_id, cents):
                return Decision("approved", cents)
            return Decision("needs_approval", cents, "billing did not confirm")
        return decision


def offline_router(message):
    def run(_prompt):
        text = message.lower()
        if any(w in text for w in ("twice", "refund", "credit", "wrong charge", "outage", "money back")):
            return "dispute"
        if any(w in text for w in ("pay", "due date")):
            return "payments"
        return "explain_bill" if "bill" in text else "other"
    return run


def route(message: str) -> str:
    system = "Classify the message. Reply with one word: " + ", ".join(TOOLS_BY_ROUTE)
    intent = complete(message, system=system, offline=offline_router(message)).strip()
    return intent if intent in TOOLS_BY_ROUTE else "other"


def offline_proposer(message, lines):
    def run(_prompt):
        if "outage" in message.lower():
            return json.dumps({"line_item_id": lines[0].id, "reason_code": "outage"})
        seen = set()
        for line in lines:
            if (line.item, line.cents) in seen:
                return json.dumps({"line_item_id": line.id, "reason_code": "duplicate_charge"})
            seen.add((line.item, line.cents))
        return "{}"
    return run


def model_proposal(message, lines) -> dict:
    system = 'Reply with JSON only: {"line_item_id": "...", "reason_code": "duplicate_charge" or "outage"}'
    bill = "\n".join(f"{x.id} {x.item} {dollars(x.cents)}" for x in lines)
    raw = complete(f"{bill}\n\nCustomer: {message}", system=system, offline=offline_proposer(message, lines))
    try:
        found = json.loads(raw)
        return found if isinstance(found, dict) else {}
    except ValueError:
        return {}


def figures_are_real(reply: str, lines: list) -> bool:
    """Every dollar figure in an explanation must appear on the bill."""
    real = {dollars(x.cents) for x in lines} | {dollars(sum(x.cents for x in lines))}
    return set(re.findall(r"\$[\d,]+\.\d\d", reply)) <= real


def handoff(account, intent, message, lines, decision=None) -> dict:
    return {"account": account, "intent": intent, "customer_said": message,
            "bill_lines_checked": [x.id for x in lines],
            "proposed_credit": dollars(decision.cents) if decision and decision.cents else None,
            "why_a_person": decision.why if decision else "asked for or needs a person"}


def write_explanation(message, lines) -> str:
    parts = ", ".join(f"{x.item} {dollars(x.cents)}" for x in lines)
    system = "Explain this bill in two sentences. Use only the figures given."
    return complete(f"{parts}\n\nCustomer: {message}", system=system, offline=lambda _: f"Your bill has: {parts}.")


@dataclass
class Reply:
    text: str
    status: str = "answered"
    packet: dict = None


def converse(gateway, account, message, propose=model_proposal, explain=write_explanation) -> Reply:
    """`account` comes from the signed-in session, never from the message."""
    intent = "other" if needs_a_person(message) else route(message)
    lines = gateway.billing.bill(account)
    if intent == "explain_bill":
        for _ in range(2):                       # one retry, then a person
            text = explain(message, lines)
            if figures_are_real(text, lines):
                return Reply(text)
        intent = "other"
    if "propose_credit" not in TOOLS_BY_ROUTE[intent]:
        return Reply("I'm passing you to a person, with the details so far.", "handoff",
                     handoff(account, intent, message, lines))
    ask = propose(message, lines)
    decision = gateway.propose_credit(account, str(ask.get("line_item_id")), str(ask.get("reason_code")))
    if decision.status in ("approved", "already_done"):
        # Built from the ledger entry: the only way "I've credited" can be said.
        done = "I've credited" if decision.status == "approved" else "We already credited"
        return Reply(f"{done} {dollars(decision.cents)} to your account.", "credited")
    text = ("A person will check and approve this credit." if decision.status == "needs_approval"
            else "I can't apply that myself, so I'm passing it to a person.")
    return Reply(text, decision.status, handoff(account, intent, message, lines, decision))
