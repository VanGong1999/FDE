#!/usr/bin/env python3
"""Recipe 02: search and Q&A over bank documents that respects permissions. Runs all seven steps."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate, search_plan
from step3_data import Identity, Index, Sources
from step4_request_path import answer
from step5_evals import run_evals
from step6_failures import Assistant, overshared
from step7_rollout import SourceSwitches, gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    identity = Identity()
    sources = Sources(identity)
    index = Index(sources)

    title(1, "Clarify")
    print("Users:      ", REQUIREMENTS.users)
    print("When unsure:", REQUIREMENTS.when_unsure)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")
    print("Search plan for someone with 1,000 documents:", search_plan(1_000))

    title(3, "Data")
    allow, deny = sources.effective_acl("D-1")
    print("D-1 allow:", sorted(allow), "deny:", sorted(deny))
    print("asha's groups after expansion:", sorted(identity.expand("asha")))

    title(4, "Request path")
    question = "What is the Project Falcon offer price per share?"
    for user in ("asha", "tom"):
        print(f"{user}: {answer(index, user, question, identity.expand(user)).text}")

    title(5, "Evals")
    scores = run_evals(index, sources, identity)
    print(scores)

    title(6, "Failure modes")
    assistant = Assistant(index, identity, time.time)
    print("Before removal, asha:", assistant.ask("asha", question).text)
    identity.users["asha"] = frozenset({"advisory"})       # removed from the deal team
    print("Removed, group cache still old:", assistant.ask("asha", question).text)
    identity.up = False
    print("Identity down, bea:", assistant.ask("bea", "Can I accept gifts from clients?").text)
    identity.up = True
    print("Over-shared documents to fix before launch:", overshared(sources) or "none")

    title(7, "Rollout")
    passed = gate(scores, security_signed_off=True)
    print("Pilot gate passed:", passed, "-> next stage:", next_stage("pilot", passed))
    switches = SourceSwitches()
    switches.turn_off("wiki")
    print("Wiki switched off:", answer(index, "bea", "Can I accept gifts from clients?",
                                       identity.expand("bea"), disabled=switches.off()).text)


if __name__ == "__main__":
    main()
