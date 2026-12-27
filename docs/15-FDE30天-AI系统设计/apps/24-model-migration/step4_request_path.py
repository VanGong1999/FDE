"""Step 4, request path: every call goes through a router with a pin table.

    app ─► router (prompt id -> prompt version + dated snapshot) ─► model ─► user
              │ canary: sticky by user, per family      │ shadow copy ─► graders only
              └ one flag per family sends traffic back to the old pair
"""
import hashlib
import json
import re

from common.llm import complete
from step3_data import NEW, OLD, REGISTRY, Prompt, is_dated_snapshot

INSTRUCTIONS = {
    "tag-ticket": "Reply with one word: billing or login.",
    "extract-order": 'Reply with JSON {"order": number, "qty": number}.',
    "summarise-chat": "Summarise in one sentence.",
    "refund-policy": "Answer from the policy: returns are accepted within 30 days.",
}
FIX = " Output the raw JSON only, with no code fence."


def offline_model(prompt: Prompt, version: str, snapshot: str):
    """Two stand-in models. The new one has a habit nobody asked for: it fences its JSON."""
    def run(text):
        if prompt.labels:
            return "billing" if "charged" in text else "login"
        if prompt.json_keys:
            order, qty = re.findall(r"\d+", text)[:2]
            raw = json.dumps({"order": int(order), "qty": int(qty)})
            return f"```json\n{raw}\n```" if snapshot == NEW and version == "v1" else raw
        if prompt.id == "refund-policy":
            return "No. Returns are accepted within 30 days."
        return f"{text}." if snapshot == NEW else "The customer needs help."
    return run


def call_model(prompt: Prompt, pin: tuple, text: str) -> str:
    version, snapshot = pin
    system = INSTRUCTIONS[prompt.id] + (FIX if version == "v2" else "")
    return complete(text, system=system, offline=offline_model(prompt, version, snapshot))


class Router:
    def __init__(self, registry: dict = REGISTRY):
        self.registry = registry
        self.pins = {i: {"old": ("v1", OLD), "new": ("v1", NEW)} for i in registry}
        self.percent = {}           # family -> share of users on the new pair
        self.rolled_back = set()
        self.verdicts = {}          # prompt id -> "pass", "fix" or "review"

    def set_pin(self, prompt_id: str, version: str, snapshot: str):
        if not is_dated_snapshot(snapshot):
            raise ValueError(f"'{snapshot}' is not a dated snapshot")
        self.pins[prompt_id]["new"] = (version, snapshot)
        self.verdicts.pop(prompt_id, None)          # a new pair needs a new verdict

    def set_canary(self, family: str, percent: int):
        waiting = [i for i, p in self.registry.items()
                   if p.family == family and self.verdicts.get(i) != "pass"]
        if percent and waiting:
            raise PermissionError(f"no passing verdict for: {', '.join(waiting)}")
        self.percent[family] = percent

    def rollback(self, family: str):
        self.rolled_back.add(family)                # takes effect on the next call

    def route(self, prompt_id: str, user: str) -> tuple:
        family = self.registry[prompt_id].family
        bucket = int(hashlib.sha256(f"{family}:{user}".encode()).hexdigest(), 16) % 100
        use_new = family not in self.rolled_back and bucket < self.percent.get(family, 0)
        return self.pins[prompt_id]["new" if use_new else "old"]

    def handle(self, prompt_id: str, user: str, text: str) -> str:
        return call_model(self.registry[prompt_id], self.route(prompt_id, user), text)

    def shadow(self, prompt_id: str, text: str, graders: list) -> dict:
        """Run the new pair in the background. No tool that writes, nothing shown to the user."""
        prompt = self.registry[prompt_id]
        tools = tuple(t for t in prompt.tools if t.startswith("read_"))
        graders.append(call_model(prompt, self.pins[prompt_id]["new"], text))
        return {"tools_allowed": tools, "shown_to_user": None}
