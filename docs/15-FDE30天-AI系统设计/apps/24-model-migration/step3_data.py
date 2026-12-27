"""Step 3, data: a registry of what each prompt is, and a replay set of what it gets asked.

Four made-up prompts stand in for three hundred.
"""
import re
from dataclasses import dataclass

OLD = "model-2025-03-01"
NEW = "model-2026-04-12"


def is_dated_snapshot(model: str) -> bool:
    """'model-latest' can move without a deploy, so only dated names are allowed."""
    return bool(re.fullmatch(r"[a-z-]+-\d{4}-\d{2}-\d{2}", model))


@dataclass(frozen=True)
class Prompt:
    id: str
    family: str
    owner: str
    grader: str                 # "code", "judge" or "person"
    cases: tuple                # real requests to replay (made up here)
    model: str = OLD
    labels: tuple = ()          # contract: answer must be one of these
    json_keys: tuple = ()       # contract: answer must be JSON with these keys
    max_words: int = 80
    tools: tuple = ()


REGISTRY = {p.id: p for p in [
    Prompt("tag-ticket", "tagging", "support-tools", "code",
           ("I was charged twice", "I can't log in"), labels=("billing", "login")),
    Prompt("extract-order", "extraction", "orders", "code",
           ("Order 4411, 2 lamps", "Order 9020, 1 desk"), json_keys=("order", "qty"),
           tools=("read_order", "update_order")),
    Prompt("summarise-chat", "summaries", "support-tools", "judge",
           ("Customer wants a refund for order 4411", "Customer asks to change address")),
    Prompt("refund-policy", "regulated", "legal", "person", ("Can I return this after 40 days?",)),
]}


def inventory_problems(registry: dict) -> list:
    problems = []
    for p in registry.values():
        if not p.owner:
            problems.append(f"{p.id}: no owner")
        if not is_dated_snapshot(p.model):
            problems.append(f"{p.id}: calls the alias '{p.model}'")
    return problems
