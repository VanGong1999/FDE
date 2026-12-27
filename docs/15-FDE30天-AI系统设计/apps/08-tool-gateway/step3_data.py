"""Step 3, data: the tool registry, who may use what, and the made-up services behind it.

Every tool starts switched off. A reply field with no tag is never returned.
"""
from dataclasses import dataclass, field


@dataclass
class Tool:
    name: str                      # domain.service.operation
    description: str
    args: dict                     # argument name -> type
    fields: dict                   # reply field -> public | internal | personal | secret
    owner: str
    risk: str = "read"             # read | write | high
    status: str = "draft"          # draft | approved | disabled
    version: int = 1


@dataclass(frozen=True)
class User:
    name: str
    entitled: frozenset            # tool names; in real life read live from identity groups
    cleared: frozenset = frozenset({"public", "internal"})


@dataclass(frozen=True)
class Agent:
    name: str
    allowed: tuple                 # name prefixes: the agent's ceiling


class Registry:
    def __init__(self, tools):
        self.tools = {t.name: t for t in tools}

    def approve(self, name: str, owner: str):
        tool = self.tools[name]
        if owner != tool.owner:
            raise PermissionError("only the owning team can switch a tool on")
        if tool.risk == "high":
            raise PermissionError("high-risk operations are not in version one")
        tool.status = "approved"


def build_registry() -> Registry:
    """A fresh registry each time, as drafted by the crawler, then approved by owners."""
    registry = Registry([
        Tool("payments.refunds.get_status", "Look up the status of a refund for an order",
             {"order_id": str},
             {"order_id": "internal", "status": "public", "customer_email": "personal"}, "payments"),
        Tool("payments.refunds.create", "Issue a refund of money for an order",
             {"order_id": str, "amount": int},
             {"refund_id": "internal", "status": "public"}, "payments", risk="write"),
        Tool("hr.directory.get_user", "Find an employee in the company directory by id",
             {"user_id": str},
             {"name": "internal", "team": "internal", "home_address": "personal",
              "salary": "secret"}, "people"),
        Tool("support.tickets.get", "Read a support ticket and its notes",
             {"ticket_id": str},
             {"ticket_id": "internal", "title": "internal", "notes": "personal"}, "support"),
        Tool("payments.accounts.delete", "Delete a payment account",
             {"account_id": str}, {"status": "public"}, "payments", risk="high"),
    ])
    for tool in registry.tools.values():
        if tool.risk != "high":
            registry.approve(tool.name, tool.owner)
    return registry


# Made-up replies from the services. `debug_token` is a new field nobody has tagged.
RECORDS = {
    "payments.refunds.get_status": {"order_id": "A-1", "status": "pending",
                                    "customer_email": "zed.canary@example.test",
                                    "debug_token": "CANARY-TOKEN-991"},
    "hr.directory.get_user": {"name": "Sam Rivera", "team": "Platform",
                              "home_address": "9 Canary Lane", "salary": "CANARY-123456"},
    "support.tickets.get": {"ticket_id": "T-7", "title": "Refund is late",
                            "notes": "Caller Zed Canary, phone 555-010-7777"},
}

SUPPORT_REP = User("rita", frozenset({"payments.refunds.get_status", "payments.refunds.create",
                                      "support.tickets.get"}))
ENGINEER = User("eli", frozenset({"hr.directory.get_user"}))
HELPDESK_AGENT = Agent("helpdesk", ("payments.", "support."))
DIRECTORY_AGENT = Agent("directory", ("hr.",))
