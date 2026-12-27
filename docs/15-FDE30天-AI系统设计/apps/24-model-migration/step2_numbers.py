"""Step 2, numbers: cost per call, then how many prompts need a person. All inputs are illustrative."""
from math import ceil

CALLS_PER_DAY = round(2_000_000 * 0.30 * 5)
PROMPTS, CODE_GRADED, JUDGE_GRADED, PERSON_ONLY = 300, 132, 123, 45
FLAG_RATE = 0.12                       # share of machine-graded prompts the replay flags
HOURS_PER_PROMPT, REVIEWER_HOURS_PER_DAY = 2, 3 * 4
INVENTORY_WEEKS, SHADOW_WEEKS, CANARY_WEEKS = 1, 1, 4
DEADLINE_WEEKS = 90 / 7


def call_cost(tokens_in, tokens_out, usd_in, usd_out) -> float:
    return (tokens_in * usd_in + tokens_out * usd_out) / 1_000_000


OLD_CALL = call_cost(1_800, 300, 3.0, 15.0)
NEW_CALL = call_cost(1_980, 375, 2.5, 10.0)     # 10% more tokens counted, 25% longer answers


def plan_weeks(prompts_for_people: int) -> int:
    review_weeks = ceil(prompts_for_people * HOURS_PER_PROMPT / REVIEWER_HOURS_PER_DAY / 5)
    return INVENTORY_WEEKS + review_weeks + SHADOW_WEEKS + CANARY_WEEKS


def estimate() -> dict:
    flagged = round((CODE_GRADED + JUDGE_GRADED) * FLAG_RATE)
    to_people = PERSON_ONLY + flagged
    review_room_days = (DEADLINE_WEEKS - INVENTORY_WEEKS - SHADOW_WEEKS - CANARY_WEEKS) * 5
    return {
        "calls_per_day": CALLS_PER_DAY,
        "old_usd_per_day": round(CALLS_PER_DAY * OLD_CALL),
        "new_usd_per_day": round(CALLS_PER_DAY * NEW_CALL),
        "bill_falls_pct": round((1 - NEW_CALL / OLD_CALL) * 100),
        "prompts_for_people": to_people,
        "review_hours": to_people * HOURS_PER_PROMPT,
        "plan_weeks_with_graders": plan_weeks(to_people),
        "plan_weeks_all_by_hand": plan_weeks(PROMPTS),
        "weeks_until_retirement": round(DEADLINE_WEEKS, 1),
        "most_prompts_people_could_review": round(review_room_days * REVIEWER_HOURS_PER_DAY / HOURS_PER_PROMPT),
        "replay_run_usd": round(PROMPTS * 200 * NEW_CALL + JUDGE_GRADED * 200 * 0.01),
        "shadow_usd_per_day": round(CALLS_PER_DAY * 0.01 * NEW_CALL),
    }
