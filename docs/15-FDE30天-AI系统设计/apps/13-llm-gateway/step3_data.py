"""Step 3, data: virtual keys, provider keys, routes and prices.

The proxy holds all of it in memory, so no request waits on a database.
Virtual keys are stored only as hashes. Provider keys never leave the gateway.
"""
import hashlib
from dataclasses import dataclass


def digest(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()


@dataclass(frozen=True)
class VirtualKey:
    team: str
    tier: int                          # 1 customer-facing, 2 internal, 3 batch
    aliases: frozenset
    approved_models: frozenset         # a fallback is only used if the team approved it
    tokens_per_minute: int
    monthly_budget_usd: float
    log_bodies: bool = False           # opt in; off by default


@dataclass(frozen=True)
class Config:
    keys: dict                         # hash -> VirtualKey
    routes: dict                       # alias -> ((provider, model), ...) in order
    prices: dict                       # model -> (usd per M in, usd per M out)


# Made-up keys for the demo.
CHAT_KEY, BATCH_KEY, STRICT_KEY = "vk-chat-demo", "vk-batch-demo", "vk-strict-demo"
PROVIDER_KEYS = {"A": "sk-provider-a-000000", "B": "sk-provider-b-000000"}


def build_config() -> Config:
    both = frozenset({"a-large", "b-large"})
    chat = frozenset({"chat-large"})
    return Config(
        keys={
            digest(CHAT_KEY): VirtualKey("chat", 1, chat, both, 100_000, 1_000, log_bodies=True),
            digest(BATCH_KEY): VirtualKey("evals", 3, frozenset({"chat-large", "batch"}), both,
                                          20_000, 5.00),
            digest(STRICT_KEY): VirtualKey("legal", 1, chat, frozenset({"a-large"}),
                                           50_000, 1_000),
        },
        routes={"chat-large": (("A", "a-large"), ("B", "b-large")),
                "batch": (("A", "a-large"),)},
        prices={"a-large": (3.00, 15.00), "b-large": (2.50, 12.00)},
    )
