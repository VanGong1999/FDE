#!/usr/bin/env python3
"""Recipe 15: a clinic phone agent with an 800 ms reply budget. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import SEQUENTIAL, STREAMED, estimate
from step3_data import Scheduler
from step4_request_path import TurnManager, end_of_turn
from step5_evals import latency, run_gates
from step6_failures import model_turn, slow_tool
from step7_rollout import gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print(f"Voice to voice: {REQUIREMENTS.median_ms} ms median, {REQUIREMENTS.p95_ms} ms p95")

    title(2, "Numbers")
    print("One after another:", " + ".join(map(str, SEQUENTIAL.values())), "ms")
    print("Streamed:         ", " + ".join(map(str, STREAMED.values())), "ms")
    for key, value in estimate().items():
        print(f"{key:28} {value:,}")

    title(3, "Data")
    scheduler = Scheduler()
    first, second = TurnManager(scheduler), TurnManager(scheduler)
    first.verify("Ana Silva", "1961-03-02")
    second.verify("Tom Reed", "1990-11-20")
    print("Caller A:", first.propose("Dr. Okafor"))
    print("Caller B:", second.propose("Dr. Okafor"))
    print("A says yes:", first.confirm("yes"))
    print("B says yes:", second.confirm("yes"))

    title(4, "Request path")
    print('"My date of birth is" + 800 ms of silence, turn over?', end_of_turn("My date of birth is", 800))
    agent = TurnManager(Scheduler())
    for clause in agent.reply("When are you open?"):
        print("  voice speaks:", clause)
    agent.barge_in("actually wait", words_played=3)
    print("Caller cut in. History keeps only:", repr(agent.history[-1][1]))
    print("Emergency:", agent.safe_reply("I have chest pain"))

    title(5, "Evals")
    print(latency())
    print(run_gates())

    title(6, "Failure modes")
    print("Model silent for 900 ms:", model_turn(900))
    print("Lookup takes 9 s:", slow_tool("Dr. Okafor", 9))

    title(7, "Rollout")
    passed = run_gates()["release"] and gate(760, 1_060, 0.015, 0,
                                             {"compliance", "clinic managers", "front desk"})
    print("Gate passed:", passed, "-> next:", next_stage("after hours, 3 clinics", passed))


if __name__ == "__main__":
    main()
