"""Step 7, rollout: start with everything reviewed and turn the dial down one type at a time."""
REVIEW_STEPS = [1.00, 0.30, 0.07]
TARGET_ESCAPED = 0.005


def next_review_rate(current: float, daily_escaped: list, zero_gates_hold: bool) -> float:
    """Lower the rate only after 14 good days of audit. Any trouble goes straight back to 100%."""
    if not zero_gates_hold or any(rate >= TARGET_ESCAPED for rate in daily_escaped[-14:]):
        return 1.00
    if len(daily_escaped) < 14:
        return current
    lower = [r for r in REVIEW_STEPS if r < current]
    return lower[0] if lower else current
