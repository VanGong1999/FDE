"""Step 6, failure modes: a bad rule goes live, and the queue gets too full."""
from step3_data import RULE_VERSION


def cancel_all_held(desk, rule_version, people: set, hour) -> list:
    """Bulk undo for a bad rule. It takes two people."""
    if len(people) < 2:
        raise PermissionError("bulk cancel needs two people")
    if rule_version != RULE_VERSION:
        return []
    held = [i for i in desk.refunds if desk.ledger.state(i) == "held"]
    for refund_id in held:
        desk.undo(refund_id, hour)
    return held


def overdue(desk, hour, target_hours=4) -> list:
    """Waiting too long goes to the shift lead. It is never approved by timeout."""
    return [r.id for r in desk.refunds.values()
            if desk.ledger.state(r.id) == "awaiting approval" and hour - r.created > target_hours]
