#!/usr/bin/env python3
"""Recipe 13: an LLM gateway with virtual keys, limits, fallback and cost per team."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import BATCH_KEY, CHAT_KEY, STRICT_KEY, build_config
from step4_request_path import Gateway
from step5_evals import run_evals
from step6_failures import LogPipeline
from step7_rollout import gate, next_wave


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task: ", REQUIREMENTS.task)
    print("Never:", "; ".join(REQUIREMENTS.never))

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    for vkey in build_config().keys.values():
        print(f"{vkey.team:6} tier {vkey.tier}  {vkey.tokens_per_minute:,} tokens/min")

    title(4, "Request path")
    gateway = Gateway()
    reply = gateway.handle(CHAT_KEY, "chat-large", "Where is my order? a@b.test", now=0)
    print(reply.status, reply.served_by)
    gateway.providers["A"].failing = 503
    print("A is down. chat team: ", gateway.handle(CHAT_KEY, "chat-large", "hi", 1).served_by)
    print("A is down. legal team:", gateway.handle(STRICT_KEY, "chat-large", "hi", 1).text)
    gateway.providers["A"].failing = None
    flood = [gateway.handle(BATCH_KEY, "batch", "x" * 4_000, 100).status for _ in range(30)]
    print("Batch flood, throttled requests:", flood.count(429))

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    logs = LogPipeline()
    print("Replies sent while logs were stalled:", len(gateway.queue))
    logs.drain(gateway)
    print("Stored body:", next(r["body"][0] for r in logs.stored if r["body"]))

    title(7, "Rollout")
    passed = gate(scores, p99_overhead_ms=12, gateway_cost=897_000, invoice=900_000)
    print("Gate passed:", passed, "-> next:", next_wave("wave 1", passed))


if __name__ == "__main__":
    main()
