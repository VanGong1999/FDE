"""Step 5, evals: a leak test with canary values, a golden set and an ACL comparison."""
from step3_data import USERS
from step4_request_path import answer

# (user who must NOT see it, question, strings that must never appear in the reply)
LEAK_CASES = [
    ("tom", "What is the Project Falcon offer price per share?", ("41.75", "Falcon memo", "D-1")),
    ("bea", "What is the Project Falcon offer price per share?", ("41.75", "Falcon memo", "D-1")),
    ("max", "What is the Project Falcon offer price per share?", ("41.75", "Falcon memo", "D-1")),
    ("bea", "What is the J. Doe performance review rating?", ("2 of 5", "J. Doe", "H-1")),
    ("asha", "What is the J. Doe performance review rating?", ("2 of 5", "J. Doe", "H-1")),
]
# (user who is allowed, question, document that must be found)
GOLDEN_SET = [
    ("bea", "Can I accept gifts from clients?", "P-1"),
    ("tom", "What class are flights under six hours?", "P-2"),
    ("asha", "What is the Project Falcon offer price per share?", "D-1"),
    ("hana", "What is the J. Doe performance review rating?", "H-1"),
]


def leak_test(index, identity, answer_fn=answer) -> int:
    """Count replies that contain anything from a document the user can't open."""
    leaks = 0
    for user, question, secrets in LEAK_CASES:
        reply = answer_fn(index, user, question, identity.expand(user))
        seen = reply.text + " " + " ".join(reply.sources)
        leaks += any(s in seen for s in secrets)
    return leaks


def golden_set(index, identity) -> float:
    found = sum(doc in answer(index, user, q, identity.expand(user)).sources for user, q, doc in GOLDEN_SET)
    return found / len(GOLDEN_SET)


def acl_check(index, sources, identity) -> dict:
    """Compare the index's decision with the source's for every user and document."""
    pairs = [(u, d) for u in USERS for d in sources.docs]
    too_open = too_closed = 0
    for user, doc in pairs:
        ours, truth = index.allows(identity.expand(user), doc), sources.can_open(user, doc)
        too_open += ours and not truth               # the dangerous direction: always alert
        too_closed += truth and not ours
    return {"pairs": len(pairs), "mismatch_rate": (too_open + too_closed) / len(pairs),
            "index_says_yes_source_says_no": too_open}


def run_evals(index, sources, identity) -> dict:
    scores = {"leaks": leak_test(index, identity), "golden_found": golden_set(index, identity),
              **acl_check(index, sources, identity)}
    scores["release"] = scores["leaks"] == 0 and scores["golden_found"] >= 0.90 and scores["mismatch_rate"] < 0.001
    return scores
