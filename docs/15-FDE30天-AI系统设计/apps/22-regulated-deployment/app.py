#!/usr/bin/env python3
"""Recipe 22: visit-note drafts for a hospital, inside the hospital's rules."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # for common/

from step1_clarify import REQUIREMENTS
from step2_numbers import estimate
from step3_data import VISIT
from step4_request_path import build
from step5_evals import (PrivateNetwork, eval_checker, is_major_edit, phrase_leaks_to_log,
                         writes_without_signature_succeed)
from step6_failures import upload, visit_ends
from step7_rollout import SIGN_OFFS, next_stage, pilot_gate


def title(n, name):
    print(f"\n=== Step {n}: {name} " + "=" * (50 - len(name)))


def main():
    title(1, "Clarify")
    print("Author:", REQUIREMENTS.author)
    print("Data may leave the account:", REQUIREMENTS.data_may_leave_the_account)

    title(2, "Numbers")
    for key, value in estimate().items():
        print(f"{key:42} {value:,}")

    title(3, "Data")
    service = build()
    service.store.put("audio", VISIT, "(recording)")
    print(service.audit.dump())

    title(4, "Request path")
    note = visit_ends(service, VISIT)
    print(note)
    try:
        service.record.write(VISIT.encounter, note)
    except PermissionError as error:
        print("Write without a signature refused:", error)
    service.sign_and_file(VISIT, note, "dr.rivera", "PT-100")
    print("Signed and filed. Audio still stored:", ("audio", VISIT.encounter) in service.store.items)

    title(5, "Evals")
    print(eval_checker())
    print("Unsigned notes in the record:", writes_without_signature_succeed())
    print("Planted phrase found in logs:", phrase_leaks_to_log())
    try:
        PrivateNetwork().connect("public-website.example")
    except ConnectionError as error:
        print("Egress test:", error)
    print("Dose edit counts as major:", is_major_edit(note, note.replace("500", "850")))

    title(6, "Failure modes")
    print(visit_ends(build(), VISIT, drafter=lambda v: []))

    def offline_phone(_):
        raise ConnectionError
    print("Upload with no network:", upload("audio", offline_phone))

    title(7, "Rollout")
    passed = pilot_gate(0.20, 0, set(SIGN_OFFS))
    print("Pilot gate passed:", passed, "-> next:", next_stage("pilot", passed))


if __name__ == "__main__":
    main()
