"""Step 7, rollout: switch on writes in order of risk. Money comes last."""
STAGES = [("shadow", set()),
          ("holds and supplier questions", {"email"}),
          ("vouchers for 20 suppliers", {"email", "voucher"}),
          ("payments under $10,000", {"email", "voucher", "pay"})]
WRONG_MATCH_LIMIT = 0.005


def gate(crashes: dict, wrong_match_rate: float) -> bool:
    return crashes["release"] and wrong_match_rate < WRONG_MATCH_LIMIT


def next_stage(current: str, passed: bool) -> str:
    names = [name for name, _ in STAGES]
    if not passed:
        return "shadow"
    return names[min(names.index(current) + 1, len(names) - 1)]
