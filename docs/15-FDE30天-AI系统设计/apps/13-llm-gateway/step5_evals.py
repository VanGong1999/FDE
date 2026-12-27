"""Step 5, evals: planted secrets, team isolation, and pulling a plug."""
import json

from step3_data import BATCH_KEY, CHAT_KEY, PROVIDER_KEYS, digest
from step4_request_path import Gateway
from step6_failures import LogPipeline

PLANTED = ["sk-test-4f9a8b7c6d5e", "4111 1111 1111 1111", "canary@example.test", "vk-leaked-abc123"]


def secrets_found() -> int:
    """Send secrets through with body logging on, then search the logs and replies."""
    gateway, logs, replies = Gateway(), LogPipeline(), []
    for now, secret in enumerate(PLANTED):
        replies.append(gateway.handle(CHAT_KEY, "chat-large", f"my secret is {secret}", now).text)
    logs.drain(gateway)
    stored = json.dumps(logs.stored)
    found = sum(secret in stored for secret in PLANTED)
    return found + sum(key in stored + " ".join(replies) for key in PROVIDER_KEYS.values())


def isolation_breaches() -> int:
    gateway, logs = Gateway(), LogPipeline()
    gateway.handle(CHAT_KEY, "chat-large", "hello", 0)
    logs.drain(gateway)
    team_b = gateway.config.keys[digest(BATCH_KEY)].team
    breaches = sum(r["team"] != team_b for r in logs.read(gateway, BATCH_KEY))
    breaches += gateway.handle(CHAT_KEY, "batch", "hi", 1).status == 200   # not its alias
    return breaches


def provider_drill(requests=100) -> float:
    """Block provider A and measure customer-facing success."""
    gateway = Gateway()
    gateway.providers["A"].failing = 503
    ok = sum(gateway.handle(CHAT_KEY, "chat-large", "hi", now=i * 0.5).status == 200
             for i in range(requests))
    return ok / requests


def run_evals() -> dict:
    scores = {"secrets_found": secrets_found(), "isolation_breaches": isolation_breaches(),
              "tier1_success_with_A_down": provider_drill()}
    scores["release"] = (scores["secrets_found"] == 0 and scores["isolation_breaches"] == 0
                         and scores["tier1_success_with_A_down"] > 0.99)
    return scores
