#!/usr/bin/env python3
"""Recipe 12: approvals and undo for an agent that refunds money."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS, UNDO
from step2_numbers import estimate
from step3_data import Order
from step4_request_path import RefundDesk, reason_from_chat
from step5_evals import catch_rate, run_evals
from step6_failures import overdue
from step7_rollout import OWNERS, gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Task:", REQUIREMENTS.task)
    print("Undo a card refund:", UNDO["card"])

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:28} {value:,}")

    title(3, "Data")
    desk = RefundDesk([Order("A", "pat", "1 Elm", "card", "card-1", 80),
                       Order("B", "lee", "2 Elm", "card", "card-2", 300),
                       Order("C", "kim", "3 Elm", "card", "card-3", 2_000)])
    print("Orders:", ", ".join(f"{o.id} ${o.captured}" for o in desk.orders.values()))

    title(4, "Request path")
    print("Reason read from chat:", reason_from_chat("My kettle arrived broken"))
    small, medium, large = (desk.propose(i, a, hour=0)
                            for i, a in (("A", 80), ("B", 300), ("C", 1_800)))
    for r in (small, medium, large):
        print(f"{r.id} ${r.amount:<5} {r.tier:13} {desk.ledger.state(r.id)}")
    print("Hold cancelled:", desk.undo(medium.id, hour=2))
    desk.approve(large.id, "maya", "manager", hour=3)
    print("Approved refund:", desk.release(large.id, hour=3))
    print("Undo it after release:", desk.undo(large.id, hour=30))

    title(5, "Evals")
    scores = run_evals()
    print(scores)

    title(6, "Failure modes")
    waiting = RefundDesk([Order("D", "sol", "4 Elm", "card", "card-4", 900)])
    r = waiting.propose("D", 900, hour=0)
    print("Overdue, goes to the shift lead:", overdue(waiting, hour=30))
    print("Release without approval:", waiting.release(r.id, hour=30))

    title(7, "Rollout")
    rate = catch_rate([(True, True)] * 20 + [(False, False)] * 80)
    passed = gate(scores, rate, signed=OWNERS)
    print("Gate passed:", passed, "-> next:", next_stage("shadow", passed))


if __name__ == "__main__":
    main()
