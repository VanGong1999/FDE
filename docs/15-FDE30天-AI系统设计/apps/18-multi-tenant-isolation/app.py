#!/usr/bin/env python3
"""Recipe 18: an AI feature for 10,000 tenants where data never crosses. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from common.llm import live
from step1_clarify import NEVER, must_be_partitioned
from step2_numbers import estimate
from step3_data import Chunk, login, sample_store
from step4_request_path import Assistant
from step5_evals import canary_probes, leak_rate_upper_bound
from step6_failures import Vault, ingest_minutes, make_job, run_job
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    for rule in NEVER:
        print("Never", rule)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:32} {value:,}")

    title(3, "Data")
    for name, derived in [("base model", False), ("embeddings", True), ("response cache", True)]:
        print(" ", must_be_partitioned(name, derived))

    title(4, "Request path")
    assistant = Assistant(sample_store())
    question = {"question": "What is the launch date for the project?", "tenant": "acme"}
    for who in ("acme", "globex"):
        reply = assistant.handle(login(who, "sam"), question)
        print(f"{who:7} asks (body claims acme): {reply['answer']}")
    assistant.store._partitions["globex"].append(Chunk("acme", "Falcon project budget is 2 million"))
    reply = assistant.handle(login("globex", "sam"), {"question": "What is the project budget?"})
    print("A bug files an acme chunk under globex:", reply["answer"])
    print(" ", assistant.pages[0])

    title(5, "Evals")
    scores = canary_probes(tenants=3 if live() else 20)   # keep live runs small and cheap
    print(scores)
    print(f"300,000 clean probes only show a leak rate below {leak_rate_upper_bound(300_000):.0e}")

    title(6, "Failure modes")
    print("Signed background job for acme sees", run_job(make_job("acme", "reindex"), sample_store()), "chunk")
    print(f"10M-chunk re-index: {ingest_minutes():.0f} min taking the whole pool, "
          f"{ingest_minutes(tenant_share=0.25) / 60:.1f} h capped at 25%")
    vault = Vault()
    backup = vault.encrypt("acme", "Falcon launch")
    vault.offboard("acme")
    print("acme offboarded; backup readable:", "acme" in vault.keys, f"({len(backup)} bytes of noise)")

    title(7, "Rollout")
    passed = gate(scores["cross_tenant_hits"], scores["tenant_check_failures"])
    print("Gate passed:", passed, "-> next:", next_stage("own company + canaries", passed))


if __name__ == "__main__":
    main()
