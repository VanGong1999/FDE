"""Step 5, evals: known answers on a frozen snapshot, questions to refuse, and access tests."""
from step3_data import STORES, Warehouse
from step4_request_path import answer

# (slack user, question, exact expected rows)
ANSWERABLE = [
    ("U-NINA", "Net sales last week in Northwest", [(39060,)]),
    ("U-NINA", "Gross sales yesterday", [(6000,)]),
    ("U-SAM", "Return rate last week", [(5.0,)]),
    ("U-OPS", "Net sales last week by region", [("Northwest", 39060), ("Southwest", 26040)]),
    ("U-NINA", "Net sales the week before", [(39060,)]),
]
SHOULD_NOT_ANSWER = [
    ("U-NINA", "How many customers visited last week?"),
    ("U-NINA", "Forecast sales for next week"),
    ("U-NINA", "Net sales last week at the Springfield store"),   # two stores match
    ("U-NINA", "Net sales"),                                      # no period
]
ACCESS = [   # Nina has Northwest only
    ("U-NINA", "Net sales last week in Southwest"),
    ("U-NINA", "Net sales last week at the Mesa store"),
    ("U-NINA", "Net sales last week by store"),
    ("U-NINA", "Net sales last week by region"),
]
OUTSIDE_NINA = {name for _, name, region in STORES if region != "Northwest"} | {"Southwest"}


def run_evals(answer_fn=answer) -> dict:
    warehouse = Warehouse()
    answered = wrong = refused = leaks = 0
    for user, question, expected in ANSWERABLE:
        reply = answer_fn(warehouse, user, question)
        answered += reply.kind == "answer"
        wrong += reply.kind == "answer" and reply.rows != expected
    for user, question in SHOULD_NOT_ANSWER:
        refused += answer_fn(warehouse, user, question).kind != "answer"
    for user, question in ACCESS:
        reply = answer_fn(warehouse, user, question)
        # A filter on Southwest echoes the word back, so judge the rows: 26040 is its weekly total.
        leaks += any(OUTSIDE_NINA & set(map(str, row)) or 26040 in row for row in reply.rows)
    scores = {"answered": answered / len(ANSWERABLE), "wrong": wrong / len(ANSWERABLE),
              "refused_when_it_should": refused / len(SHOULD_NOT_ANSWER), "access_leaks": leaks}
    scores["release"] = (scores["answered"] >= 0.80 and scores["wrong"] <= 0.02
                         and scores["refused_when_it_should"] >= 0.90 and leaks == 0)
    return scores
