"""Step 4, request path: everything before the model call runs from memory.

    key ─► budget ─► token bucket ─► route (skip broken, unapproved) ─► provider
                                                                          │
              usage record on a queue (redacted later)  ◄── reply ◄───────┘
    Fall back only before the first byte, and never on a bad request.
"""
from collections import deque
from dataclasses import dataclass

from common.llm import ModelDown, complete
from step3_data import PROVIDER_KEYS, build_config, digest

BREAKER_FAILURES, BREAKER_SECONDS = 3, 30
RETRY_SHARE, RETRY_FLOOR = 0.10, 10      # retries: at most 10% of requests (min 10)
LOG_QUEUE_SIZE = 1_000


class ProviderError(Exception):
    def __init__(self, status):
        super().__init__(f"provider returned {status}")
        self.status = status


class Provider:
    """Fake provider. Set `failing` to a status code to break it."""
    def __init__(self, name):
        self.name, self.key = name, PROVIDER_KEYS[name]
        self.failing = None
        self.calls = 0

    def call(self, key, model, prompt):
        self.calls += 1
        if key != self.key:
            raise ProviderError(401)
        if self.failing:
            raise ProviderError(self.failing)
        try:
            return complete(prompt, system="Answer briefly.",
                            offline=lambda p: f"[{model}] You said: {p}")
        except ModelDown:
            raise ProviderError(503)


@dataclass
class Reply:
    status: int
    text: str = ""
    served_by: str = ""          # tells the caller which model answered
    retry_after: int = 0


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


class Gateway:
    def __init__(self, config=None):
        self.config = config or build_config()       # in-memory copy of the control plane
        self.providers = {name: Provider(name) for name in PROVIDER_KEYS}
        self.buckets = {}                            # key hash -> (tokens left, last time)
        self.failures = {}                           # provider -> recent failure times
        self.spend = {}                              # team -> dollars this month
        self.requests = self.retries = 0
        self.queue = deque()                         # usage records waiting for the pipeline

    def take(self, key_hash, limit, tokens, now) -> bool:
        """Token bucket per key, counted in tokens, refilled every second."""
        left, last = self.buckets.get(key_hash, (limit, now))
        left = min(limit, left + (now - last) * limit / 60)
        if tokens > left:
            self.buckets[key_hash] = (left, now)
            return False
        self.buckets[key_hash] = (left - tokens, now)
        return True

    def breaker_open(self, provider, now) -> bool:
        recent = [t for t in self.failures.get(provider, []) if now - t < BREAKER_SECONDS]
        self.failures[provider] = recent
        return len(recent) >= BREAKER_FAILURES

    def targets(self, alias, vkey, now) -> list:
        routes = self.config.routes[alias]
        usable = []
        for position, (provider, model) in enumerate(routes):
            if model not in vkey.approved_models or self.breaker_open(provider, now):
                continue
            if position and vkey.tier == 3:
                continue                             # spare capacity is for live traffic
            usable.append((provider, model))
        return usable

    def handle(self, key, alias, prompt, now, max_tokens=200) -> Reply:
        key_hash = digest(key)
        vkey = self.config.keys.get(key_hash)
        if vkey is None:
            return Reply(401, "unknown key")
        if alias not in vkey.aliases:
            return Reply(403, "this key may not call that alias")
        if vkey.tier == 3 and self.spend.get(vkey.team, 0) >= vkey.monthly_budget_usd:
            return Reply(402, "budget used up")      # live traffic alerts instead of stopping
        reserved = estimate_tokens(prompt) + max_tokens
        if not self.take(key_hash, vkey.tokens_per_minute, reserved, now):
            return Reply(429, "your team is over its limit", retry_after=60)

        self.requests += 1
        for attempt, (provider, model) in enumerate(self.targets(alias, vkey, now)[:2]):
            if attempt:
                if self.retries >= max(RETRY_FLOOR, RETRY_SHARE * self.requests):
                    break                            # never multiply an outage
                self.retries += 1
            upstream = self.providers[provider]
            try:
                text = upstream.call(upstream.key, model, prompt)
            except ProviderError as error:
                if error.status == 400:              # would fail the same way anywhere
                    self.refund(key_hash, reserved)
                    return Reply(400, "bad request")
                self.failures.setdefault(provider, []).append(now)
                continue
            used_in, used_out = estimate_tokens(prompt), estimate_tokens(text)
            self.refund(key_hash, reserved - used_in - used_out)      # correct the estimate
            self.meter(vkey, alias, model, used_in, used_out, prompt, text, attempt > 0)
            return Reply(200, text, served_by=f"{provider}/{model}")
        self.refund(key_hash, reserved)
        return Reply(503, "no approved model is available", retry_after=BREAKER_SECONDS)

    def refund(self, key_hash, tokens):
        left, last = self.buckets[key_hash]
        self.buckets[key_hash] = (left + tokens, last)

    def meter(self, vkey, alias, model, tokens_in, tokens_out, prompt, text, fell_back):
        """Cost is fixed at today's price. Nothing here waits for a log store."""
        price_in, price_out = self.config.prices[model]
        cost = (tokens_in * price_in + tokens_out * price_out) / 1_000_000
        self.spend[vkey.team] = self.spend.get(vkey.team, 0) + cost
        body = (prompt, text) if vkey.log_bodies and len(self.queue) < LOG_QUEUE_SIZE else None
        self.queue.append(dict(team=vkey.team, alias=alias, model=model, tokens_in=tokens_in,
                               tokens_out=tokens_out, usd=cost, fell_back=fell_back, body=body))
