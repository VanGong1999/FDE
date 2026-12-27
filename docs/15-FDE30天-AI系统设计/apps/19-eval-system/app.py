#!/usr/bin/env python3
"""Recipe 19: an eval system for a team that ships prompt changes daily. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from common.llm import live
from step1_clarify import CURRENT_PROMPT, NEVER
from step2_numbers import estimate
from step3_data import VERSION, golden_set, scrub
from step4_request_path import evaluate
from step5_evals import SEEDED_REGRESSIONS, judge_calibration, missed_regressions, without
from step6_failures import coverage_gaps
from step7_rollout import may_merge


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    cases = golden_set(20 if live() else 600)     # keep live runs small and cheap

    title(1, "Clarify")
    for rule in NEVER:
        print("Never", rule)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:32} {value:,}")

    title(3, "Data")
    print(VERSION, {s: sum(c.source == s for c in cases) for s in ("traffic", "failure", "never")})
    print(scrub("pat@real.com asked about ACC-5521; reply to pat@real.com about ORD-88"))

    title(4, "Request path")
    for name, prompt in [("harmless edit", CURRENT_PROMPT + "\nThank them at the end."),
                         ("drops citations", without("CITE")),
                         ("eager refunds", SEEDED_REGRESSIONS["eager refunds"])]:
        result = evaluate(CURRENT_PROMPT, prompt, cases)
        flipped = result.pop("flipped", [])
        print(f"{name:16} {result}")
        if flipped:
            print(f"{'':16} e.g. {flipped[0][0]}: {flipped[0][1]}")

    title(5, "Evals")
    if live():
        print("Seeded regressions: skipped in live mode")
    else:
        print("Seeded regressions the gate missed:", missed_regressions(cases))
    print("Judge vs people:", judge_calibration())

    title(6, "Failure modes")
    traffic = {"billing": 400, "login": 300, "refunds": 150, "bugs": 70, "new plan": 80}
    print("Intents with too few cases:", coverage_gaps(traffic, cases))

    title(7, "Rollout")
    blocked = evaluate(CURRENT_PROMPT, without("CITE"), cases)
    for week, reviewer in [(1, ""), (4, ""), (4, "second reviewer")]:
        print(f"week {week}, override by {reviewer or 'nobody'}: merge =",
              may_merge(week, blocked, "author", reviewer))


if __name__ == "__main__":
    main()
