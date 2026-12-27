"""Step 6, failure modes: crashes, poison documents, full queues and surges."""
from collections import Counter

MAX_ATTEMPTS = 3


def run_queue(pipeline, docs) -> list:
    """At-least-once delivery. A document that keeps failing goes to a dead-letter list."""
    queue, attempts, dead = list(docs), Counter(), []
    while queue:
        doc = queue.pop(0)
        try:
            pipeline.process(doc)
        except Exception:
            attempts[doc.id] += 1
            if attempts[doc.id] >= MAX_ATTEMPTS:
                dead.append(doc.id)
                pipeline.outcome[doc.id] = "dead letter"
            else:
                queue.append(doc)           # redelivered: the writer's key makes this safe
    return dead


def review_order(pipeline) -> list:
    """Oldest deadline first, then the biggest claim."""
    def key(item):
        doc, record, _ = item[1]
        try:
            amount = float(record["amount"].value)
        except (TypeError, ValueError):
            amount = 0.0
        return (doc.received, -amount)
    return [doc_id for doc_id, _ in sorted(pipeline.review.items(), key=key)]


def backlog_alert(pipeline, capacity: int) -> str:
    """A full queue raises an alert. It never lowers a threshold by itself."""
    waiting = len(pipeline.review)
    return f"ALERT: {waiting} waiting, capacity {capacity}" if waiting > capacity else "ok"


def noisy_senders(pipeline, docs, usual_review_rate: float = 0.10, minimum: int = 2) -> list:
    """A new form layout shows up as one sender's review rate jumping."""
    total, flagged = Counter(), Counter()
    for doc in docs:
        if doc.id in pipeline.outcome:
            total[doc.sender] += 1
            flagged[doc.sender] += doc.id in pipeline.review
    return [s for s in total if total[s] >= minimum and flagged[s] / total[s] > usual_review_rate]


def declare_surge(approved_by: str) -> dict:
    if not approved_by:
        raise PermissionError("a named person has to switch surge mode on")
    return {"surge": True, "approved_by": approved_by, "audit_keeps_running": True}
