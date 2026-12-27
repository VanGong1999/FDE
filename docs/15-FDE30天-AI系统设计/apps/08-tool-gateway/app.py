#!/usr/bin/env python3
"""Recipe 08: a tool gateway between AI agents and internal services. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import HELPDESK_AGENT, SUPPORT_REP, build_registry
from step4_request_path import Gateway, NeedsConfirmation, Refused, pick_tool
from step5_evals import run_evals
from step6_failures import NoIdentityProvider, Session
from step7_rollout import gate, next_ring, switch_off


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task:", REQUIREMENTS.task)
    print("Allowed only when:", "; ".join(REQUIREMENTS.allowed_when))

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:30} {value:,}")

    title(3, "Data")
    registry = build_registry()
    for tool in registry.tools.values():
        print(f"{tool.name:30} {tool.risk:6} {tool.status}")

    title(4, "Request path")
    gateway = Gateway(registry)
    user, agent = SUPPORT_REP, HELPDESK_AGENT
    task = "what is the status of the refund for order A-1"
    name = pick_tool(task, gateway.search(task, user, agent))
    print("Picked:", name, "with schema", list(gateway.schema(name, user, agent)))
    print("Reply, trimmed:", gateway.call(name, {"order_id": "A-1"}, user, agent))
    refund = {"order_id": "A-1", "amount": 40}
    try:
        gateway.call("payments.refunds.create", refund, user, agent, key="k1")
    except NeedsConfirmation as ask:
        print("Gateway asks:", ask)
        for attempt in ("first call", "retry"):
            reply = gateway.call("payments.refunds.create", refund, user, agent,
                                 approval=ask.approval, key="k1")
            print(f"  {attempt}: {reply}")
    print("Refunds actually made:", gateway.services.writes)

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    try:
        Session(NoIdentityProvider(build_registry()), user, agent).call(name, {"order_id": "A-1"})
    except Refused as no:
        print("Identity provider down:", no)
    loop = Session(gateway, user, agent, budget=2)
    try:
        for _ in range(100):
            loop.call(name, {"order_id": "A-1"})
    except Refused as no:
        print("Runaway loop stopped:", no)

    title(7, "Rollout")
    passed = gate(scores, overhead_ms=32)
    print("Ring 1 gate passed:", passed, "-> next:", next_ring("ring 1", passed))
    switch_off(registry, tool=name)
    print("After switching off one tool, search finds:",
          [n for n, _ in gateway.search(task, user, agent)])


if __name__ == "__main__":
    main()
