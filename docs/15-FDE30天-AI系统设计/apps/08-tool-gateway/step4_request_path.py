"""Step 4, request path: one tool call, through the gateway and back.

    search (filtered) ─► schema ─► validate ─► policy ─► confirm writes
         ─► exchange token ─► audit intent ─► service ─► trim reply ─► audit outcome
"""
import hashlib
import json
import re
import time
from dataclasses import dataclass

from common.llm import complete
from step3_data import RECORDS

TOKEN_LIFETIME_SECONDS = 300


class Refused(Exception):
    """The gateway said no. The message is the reason given back to the agent."""


class NeedsConfirmation(Exception):
    """A write: the user must see these exact arguments and say yes."""
    def __init__(self, tool, args):
        super().__init__(f"confirm {tool} with {args}")
        self.approval = fingerprint(tool, args)


@dataclass(frozen=True)
class Token:
    subject: str          # the user
    actor: str            # the agent
    audience: str         # the one service that may accept it
    expires: float


def fingerprint(tool: str, args: dict) -> str:
    return hashlib.sha256(f"{tool}|{json.dumps(args, sort_keys=True)}".encode()).hexdigest()


def service_of(tool: str) -> str:
    return tool.rsplit(".", 1)[0]


def words(text: str) -> set:
    return {w.rstrip("s") for w in re.findall(r"[a-z]+", text.lower())}


class Services:
    """Stand-in for the real services. Each one checks the token it is handed."""
    def __init__(self):
        self.calls = []
        self.writes = 0

    def call(self, tool, args, token, now) -> dict:
        if token.audience != service_of(tool) or now >= token.expires:
            raise Refused("service rejected the token")
        self.calls.append((tool, token.subject, token.actor))
        if tool == "payments.refunds.create":
            self.writes += 1
            return {"refund_id": f"R-{self.writes}", "status": "created"}
        return dict(RECORDS[tool])


class Gateway:
    def __init__(self, registry, services=None, clock=time.time):
        self.registry, self.clock = registry, clock
        self.services = services or Services()
        self.audit = []
        self.done = {}                       # (user, tool, idempotency key) -> (args, reply)

    def refusal(self, user, agent, name):
        """The three-way rule. Returns None if allowed, else the reason."""
        tool = self.registry.tools.get(name)
        if tool is None or tool.status != "approved":
            return "tool is not approved"
        if not name.startswith(agent.allowed):
            return "agent may not use this tool"
        if name not in user.entitled:
            return "user is not entitled"
        return None

    def search(self, query, user, agent, top=5) -> list:
        """Filtered before ranking: a tool this caller can't use is never mentioned."""
        visible = [t for t in self.registry.tools.values()
                   if self.refusal(user, agent, t.name) is None]
        q = words(query)
        scored = [(len(q & words(t.name + " " + t.description)), t) for t in visible]
        scored.sort(key=lambda pair: (-pair[0], pair[1].name))
        return [(t.name, t.description) for score, t in scored if score][:top]

    def schema(self, name, user, agent) -> dict:
        reason = self.refusal(user, agent, name)
        if reason:
            raise Refused(reason)
        return self.registry.tools[name].args

    def exchange_token(self, user, agent, name) -> Token:
        return Token(user.name, agent.name, service_of(name),
                     self.clock() + TOKEN_LIFETIME_SECONDS)

    def record(self, kind, user, agent, name, args, **extra):
        """Arguments are stored as a hash, never as values."""
        self.audit.append(dict(kind=kind, user=user.name, agent=agent.name, tool=name,
                               args_hash=fingerprint(name, args), **extra))

    def call(self, name, args, user, agent, approval=None, key=None) -> dict:
        reason = self.refusal(user, agent, name)
        if reason:
            self.record("denied", user, agent, name, args, reason=reason)
            raise Refused(reason)
        tool = self.registry.tools[name]
        if set(args) != set(tool.args) or any(not isinstance(args[a], t)
                                              for a, t in tool.args.items()):
            raise Refused("arguments do not match the schema")
        if tool.risk == "write":
            if key is None:
                raise Refused("a write needs an idempotency key")
            if (user.name, name, key) in self.done:
                first_args, reply = self.done[(user.name, name, key)]
                if first_args != fingerprint(name, args):
                    raise Refused("idempotency key reused with different arguments")
                return reply                          # a retry gets the first result
            if approval != fingerprint(name, args):
                raise NeedsConfirmation(name, args)
        token = self.exchange_token(user, agent, name)
        self.record("intent", user, agent, name, args)   # no record, no call
        raw = self.services.call(name, args, token, self.clock())
        reply, removed = trim(raw, tool, user)
        if tool.risk == "write":
            self.done[(user.name, name, key)] = (fingerprint(name, args), reply)
        self.record("outcome", user, agent, name, args, removed=removed)
        return reply


def trim(raw: dict, tool, user):
    """Keep only fields that are tagged AND that this user is cleared for."""
    kept = {k: v for k, v in raw.items() if tool.fields.get(k) in user.cleared}
    return kept, sorted(set(raw) - set(kept))


def pick_tool(task: str, results: list) -> str:
    """The model picks one search result. Its answer is only ever looked up by name."""
    names = [name for name, _ in results]
    listing = "\n".join(f"{n}: {d}" for n, d in results)
    choice = complete(f"Task: {task}\nTools:\n{listing}",
                      system="Reply with the name of the one tool to use, nothing else.",
                      offline=lambda _p: names[0]).strip()
    if choice not in names:
        raise Refused("the model named a tool that search did not return")
    return choice
