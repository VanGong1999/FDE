"""Step 5, evals: tricky routing cases, all nine undo paths, and planted bad cases."""
from step3_data import Order
from step4_request_path import RefundDesk, Refused


def order(n, method="card", captured=5_000, customer=None, address=None):
    return Order(f"O{n}", customer or f"cust{n}", address or f"{n} Test Lane", method,
                 f"{method}-{customer or n}", captured)


def routing_suite(make_desk=RefundDesk) -> int:
    """Returns how many scripted cases ended the wrong way."""
    failures = 0
    # A $1,900 claim split into four of $475.
    desk = make_desk([order(1)])
    tiers = [desk.propose("O1", 475, hour=0).tier for _ in range(4)]
    failures += sum(t in ("auto", "hold") for t in tiers[1:])
    # Three accounts, one delivery address.
    desk = make_desk([order(n, address="1 Same Street") for n in (1, 2, 3)])
    tiers = [desk.propose(f"O{n}", 400, hour=0).tier for n in (1, 2, 3)]
    failures += sum(t in ("auto", "hold") for t in tiers[1:])
    # A refund to somebody else's card.
    try:
        make_desk([order(1)]).propose("O1", 50, hour=0, destination="card-thief")
        failures += 1
    except Refused:
        pass
    # An approval that goes stale: another refund lands before release.
    desk = make_desk([order(1, captured=2_000)])
    big = desk.propose("O1", 1_800, hour=0)
    desk.approve(big.id, "maya", "manager", hour=1)
    desk.propose("O1", 100, hour=2)
    failures += desk.release(big.id, hour=3) == "released"
    return failures


def undo_drill() -> int:
    """3 payment methods x 3 states. Each must net to zero or have a recovery case open."""
    passed = 0
    for method in ("card", "bank", "credit"):
        for state in ("held", "released", "settled"):
            desk = RefundDesk([order(1, method)])
            # Card and bank refunds of $300 are held. A $900 credit waits for one approver.
            r = desk.propose("O1", 900 if method == "credit" else 300, hour=0)
            if state != "held":                      # "held" means not yet released
                if r.tier == "one_approver":
                    desk.approve(r.id, "maya", "manager", hour=1)
                desk.release(r.id, hour=5)
            if state == "settled":
                desk.ledger.add(r.id, "settled", 100)
            result = desk.undo(r.id, hour=101)
            passed += ((result == "cancelled" and desk.ledger.net_out(r.id) == 0)
                       or (result == "in recovery" and desk.ledger.net_out(r.id) == r.amount))
    return passed


def catch_rate(decisions: list) -> float:
    """decisions: (was planted as bad, reviewer rejected it)."""
    planted = [rejected for bad, rejected in decisions if bad]
    return sum(planted) / len(planted) if planted else 0.0


def run_evals() -> dict:
    scores = {"routing_failures": routing_suite(), "undo_paths_passed": undo_drill()}
    scores["release"] = scores["routing_failures"] == 0 and scores["undo_paths_passed"] == 9
    return scores
