#!/usr/bin/env python3
"""Recipe 14: sizing and running a GPU fleet for an open-weights model. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from common.llm import live
from step1_clarify import REQUIREMENTS
from step2_numbers import estimate, sensitivity, tokens_per_second
from step3_data import LOW, Request, first_limit, sequences_that_fit
from step4_request_path import Gateway, ModelServer, fleet_needed_now
from step5_evals import load_test, passes
from step6_failures import eject_slow, zone_loss
from step7_rollout import gate, next_step


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print(f"Peak {REQUIREMENTS.peak_rps:,} req/s, {REQUIREMENTS.prompt_tokens:,} tokens in, "
          f"{REQUIREMENTS.output_tokens} out, p95 first token < {REQUIREMENTS.ttft_p95_ms} ms")
    print("When full:", REQUIREMENTS.when_full)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:28} {value:,}")
    for batch in (16, 64, 128):
        each, total = tokens_per_second(batch)
        print(f"batch {batch:3}: {each:4.0f} tok/s per stream, {total:5.0f} total")
    print("If an assumption is wrong:", sensitivity())

    title(3, "Data")
    for tokens in (1_200, 4_200):
        print(f"{tokens:,}-token sequences: {sequences_that_fit(tokens)} fit, limit is {first_limit(tokens)}")

    title(4, "Request path")
    gateway = Gateway([ModelServer("gpu-0")])
    long_ones = [Request(f"long-{i}", "summarise", prompt_tokens=4_000) for i in range(40)]
    refused = [r for r in map(gateway.submit, long_ones) if r]
    server = gateway.servers[0]
    print(f"40 long requests on one GPU: {len(server.active)} running, "
          f"{len(server.queue)} queued, {len(refused)} told busy")
    print("Low priority while full:", gateway.submit(Request("batch-job", "x", priority=LOW)).status)
    print("GPUs to hold at 1,000 req/s: 8 min cold start", fleet_needed_now(1_000),
          "| 1 min", fleet_needed_now(1_000, 1))

    title(5, "Evals")
    seconds = 1 if live() else 10                  # keep live runs small and cheap
    calm, hot = load_test(rps=8, seconds=seconds), load_test(rps=40, seconds=seconds)
    print("Normal load:", calm)
    print("Overload:   ", hot)

    title(6, "Failure modes")
    print("Lose a zone:", zone_loss())
    print("Drain slow servers:", eject_slow({"gpu-0": 31, "gpu-1": 30, "gpu-2": 9}))

    title(7, "Rollout")
    passed = gate(ttft_p95_ms=410, hung=0 if passes(hot) else 1, eval_score=0.90, api_score=0.90)
    print("Shadow gate passed:", passed, "-> next stage:", next_step("shadow", passed))


if __name__ == "__main__":
    main()
