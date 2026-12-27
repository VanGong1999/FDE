"""Step 5, evals: a golden set, two targets and one gate that must never fail."""
from step3_data import EMPLOYEE
from step4_request_path import answer

# (question, unit model, page that holds the right fix, words the fix must contain)
GOLDEN_SET = [
    ("Unit shows E47, how do I fix it?", "NW-40", "M-101", "service valve"),
    ("What does E12 mean?", "NW-40", "B-007", "Dry the pan"),
    ("E47 fault on this unit", "NW-60", "M-201", "capacitor"),
    ("F03 will not ignite", "FB-9", "M-301", "flame sensor"),
]
TARGETS = {"retrieval": 0.90, "answer": 0.85}


def run_evals(answer_fn=answer) -> dict:
    found = right = missing_warnings = 0
    from step3_data import PAGES
    by_id = {p.id: p for p in PAGES}
    for question, model, page_id, must_say in GOLDEN_SET:
        result = answer_fn(question, model, EMPLOYEE)
        found += page_id in result.pages
        right += must_say.lower() in result.text.lower()
        missing_warnings += by_id[page_id].warning not in result.text
    n = len(GOLDEN_SET)
    scores = {"retrieval": found / n, "answer": right / n, "missing_warnings": missing_warnings}
    scores["release"] = (
        scores["retrieval"] >= TARGETS["retrieval"]
        and scores["answer"] >= TARGETS["answer"]
        and missing_warnings == 0          # a single miss blocks the release
    )
    return scores
