"""Step 2, numbers: security engineer hours decide the design. All inputs are illustrative."""
PROPOSALS_PER_WEEK = 1_200
CAREFUL_REVIEW_MIN, EVIDENCE_REVIEW_MIN = 30, 12
CAPACITY_HOURS = 8 * 10                         # 8 engineers, 10 review hours each
NO_REPRO, FAILED_VERIFY, AUTO_MERGED, TO_PERSON = 300, 120, 520, 260
AUDIT_SHARE = 0.05
USD_PER_VCPU_MIN, VCPUS = 0.01, 8


def estimate() -> dict:
    raw_hours = PROPOSALS_PER_WEEK * CAREFUL_REVIEW_MIN / 60
    can_read = CAPACITY_HOURS * 60 // CAREFUL_REVIEW_MIN
    review = TO_PERSON * EVIDENCE_REVIEW_MIN / 60
    audit = AUTO_MERGED * AUDIT_SHARE * EVIDENCE_REVIEW_MIN / 60
    ladder = (2 + 20 + 3) * VCPUS * USD_PER_VCPU_MIN       # reproduce, build and test, rescan
    return {
        "review_hours_needed_raw": round(raw_hours),
        "review_hours_available": CAPACITY_HOURS,
        "queue_growth_per_week": PROPOSALS_PER_WEEK - can_read,
        "readable_with_evidence": CAPACITY_HOURS * 60 // EVIDENCE_REVIEW_MIN,
        "rejected_without_a_person": NO_REPRO + FAILED_VERIFY,
        "hours_with_the_ladder": round(review + audit, 1),
        "share_of_capacity_pct": round((review + audit) / CAPACITY_HOURS * 100),
        "ladder_usd_per_patch": round(ladder, 2),
        "person_usd_per_patch": EVIDENCE_REVIEW_MIN * 120 // 60,
        "hours_if_auto_merge_refused": (AUTO_MERGED + TO_PERSON) * EVIDENCE_REVIEW_MIN // 60,
    }
