"""Step 5, evals: test the alarm itself, with a planted regression it must catch."""
from dataclasses import replace

from step2_numbers import allocate
from step3_data import LAST_WEEK, Warehouse
from step4_request_path import run_week, score
from step6_failures import alerts

QUOTAS = allocate(budget=4_000, floor=300)
JUDGE_AGREEMENT_NEEDED = 0.85


def fire_drill() -> dict:
    """Change only the index for one week. The alert must fire and name that field."""
    wh = Warehouse()
    for week, manifest in (("before", LAST_WEEK), ("drill", replace(LAST_WEEK, index="index-18"))):
        score(wh, run_week(wh, week, manifest), QUOTAS)
    found = alerts(wh, "before", "drill")
    return {
        "detected": [a["intent"] for a in found],
        "attributed_to": sorted({field for a in found for field in a["changed"]}),
        "untagged_traces": wh.untagged(),
    }


def judge_agreement(judge_labels: list, human_labels: list) -> float:
    same = sum(j == h for j, h in zip(judge_labels, human_labels))
    return same / len(human_labels)


def release_gate(drill: dict, agreement: float) -> bool:
    """Alerts may page only if nothing is untagged, the drill is caught and the judge is trusted."""
    return (drill["untagged_traces"] == 0
            and drill["detected"] == ["billing"]
            and drill["attributed_to"] == ["index"]
            and agreement >= JUDGE_AGREEMENT_NEEDED)
