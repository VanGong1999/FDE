#!/usr/bin/env python3
"""Recipe 16: cutting a $400,000 monthly model bill in half. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from common.llm import live
from step1_clarify import AGREEMENTS, TARGET_SAVING_USD
from step2_numbers import baseline, estimate, ladder
from step3_data import STABLE_PREFIX, build_prompt, cached_share
from step4_request_path import Gateway, Request
from step5_evals import cache_leak_test, half_width_paired, half_width_separate
from step6_failures import alerts, prefix_is_stable
from step7_rollout import ORDER, growth_report


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print(f"Target: save ${TARGET_SAVING_USD:,} a month")
    for a in AGREEMENTS.values():
        print(f"  {a.feature:10} no more than {a.margin_points} point worse on: {a.metric}")

    title(2, "Numbers")
    base = baseline()
    print(f"Bill ${base['total']:,}: input ${base['input']:,}, of which repeated prefix ${base['repeated_prefix']:,}")
    for name, saved in ladder().items():
        print(f"  {name:20} -${saved:,}")
    for key, value in estimate().items():
        print(f"{key:20} {value:,}")

    title(3, "Data")
    good = [build_prompt(n, "Monday", [], "hi") for n in ("Ana", "Bo")]
    bad = [f"Customer: {n}\n{STABLE_PREFIX}Question: hi" for n in ("Ana", "Bo")]
    print(f"Reusable prefix: stable part first {cached_share(*good):.0%}, name first {cached_share(*bad):.0%}")

    title(4, "Request path")
    gateway = Gateway()
    for request in (Request("acme", "How do I export my data?"),
                    Request("acme", "how do I export my data"),
                    Request("globex", "How do I export my data?"),
                    Request("acme", "Why was I charged twice?", intent="billing", account_data="acct 7")):
        print(f"  {request.tenant:7} {request.question:28} -> {gateway.handle(request)[1]}")

    title(5, "Evals")
    print(f"500 separate samples: +/-{half_width_separate():.1f} points. "
          f"2,000 paired: +/-{half_width_paired():.1f}")
    per_tenant = 2 if live() else 250              # keep live runs small and cheap
    print("Planted personal questions:", cache_leak_test(per_tenant=per_tenant))

    title(6, "Failure modes")
    print("Prefix stable:", prefix_is_stable())
    print("Alerts:", alerts(cached_token_share=0.0, escalation_rate=0.1))

    title(7, "Rollout")
    for weeks, levers in ORDER:
        print(f"  {weeks:11} {', '.join(levers)}")
    print("If traffic grows 30%:", growth_report(base["total"], estimate()["new_bill"]))


if __name__ == "__main__":
    main()
