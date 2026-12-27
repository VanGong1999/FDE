"""Step 2, numbers: compute is cheap; clinician minutes decide. All inputs are illustrative."""
CLINICIANS, VISITS_EACH, VISIT_MINUTES = 1_200, 18, 15
FROM_SCRATCH_MIN, MAJOR_EDIT_MIN = 7, 9
REVIEW_WITH_LINKS_MIN, REVIEW_WITHOUT_LINKS_MIN = 2, 4
GPUS, GPU_USD_PER_HOUR = 8, 3
AUDIT_EVENTS_PER_VISIT = 12


def minutes_saved(p_major: float, review: float = REVIEW_WITH_LINKS_MIN) -> float:
    """Saving per visit when a share p_major of drafts need major edits."""
    return FROM_SCRATCH_MIN - (review * (1 - p_major) + MAJOR_EDIT_MIN * p_major)


def break_even(review: float = REVIEW_WITH_LINKS_MIN) -> float:
    return (FROM_SCRATCH_MIN - review) / (MAJOR_EDIT_MIN - review)


def estimate() -> dict:
    visits = CLINICIANS * VISITS_EACH
    gpu_month = GPUS * GPU_USD_PER_HOUR * 24 * 30
    saved = minutes_saved(0.20)
    return {
        "visits_per_day": visits,
        "audio_hours_per_day": visits * VISIT_MINUTES // 60,
        "input_tokens_per_day_millions": round(visits * 4_000 / 1e6),
        "busiest_hour_notes": round(visits * 0.15),
        "gpu_usd_per_month": gpu_month,
        "gpu_usd_per_visit": round(gpu_month / (visits * 22), 2),
        "minutes_saved_per_visit": round(saved, 1),
        "minutes_saved_per_clinician_day": round(saved * VISITS_EACH),
        "hours_saved_per_day": round(saved * visits / 60),
        "minutes_per_clinician_day_without_links":
            round(minutes_saved(0.20, REVIEW_WITHOUT_LINKS_MIN) * VISITS_EACH),
        "break_even_major_edits_pct": round(break_even() * 100),
        "break_even_without_links_pct": round(break_even(REVIEW_WITHOUT_LINKS_MIN) * 100),
        "audit_events_per_day": visits * AUDIT_EVENTS_PER_VISIT,
    }
