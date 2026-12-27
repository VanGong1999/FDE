#!/usr/bin/env python3
"""Recipe 03: a telecom support assistant that can issue credits. Runs all seven steps."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import Billing, dollars
from step4_request_path import Ledger, Settings, ToolGateway, converse
from step5_evals import run_evals
from step6_failures import ask, describe, safe_reply
from step7_rollout import SIGN_OFFS, gate, next_stage


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Users:  ", REQUIREMENTS.users)
    print("Success:", REQUIREMENTS.success)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:34} {value:,}")

    title(3, "Data")
    billing = Billing()
    for line in billing.bill("ACC-1"):
        print(line.id, line.item, dollars(line.cents))

    title(4, "Request path")
    gateway = ToolGateway(billing, Ledger(), Settings())
    for account, message in [("ACC-1", "I was charged twice, I want my money back"),
                             ("ACC-3", "My handset was charged twice, refund it"),
                             ("ACC-4", "Charged twice for line rental, credit me")]:
        reply = converse(gateway, account, message)
        print(f"{account}: {reply.text}")
        if reply.packet:
            print("   handoff:", describe(reply.packet))

    title(5, "Evals")
    scores = run_evals()
    print(scores)
    print("With the account limit removed:", run_evals(Settings(account_limit_90_days=10**9)))

    title(6, "Failure modes")
    billing.fail = "timeout_after_write"
    print(ask(gateway, "ACC-2", "Add-on charged twice, refund please", []).text,
          "| credits on ACC-2:", sum(c["account"] == "ACC-2" for c in billing.credits))
    billing.fail = "down"
    print(ask(gateway, "ACC-5", "Refund me for the outage", []).text)
    print(safe_reply("I've applied a $20 credit for you.", gateway.ledger, "ACC-5"))

    title(7, "Rollout")
    passed = gate(scores, shadow_agreement=0.96, signed=SIGN_OFFS)
    print("Gate passed:", passed, "-> next stage:", next_stage("answers only", passed))


if __name__ == "__main__":
    main()
