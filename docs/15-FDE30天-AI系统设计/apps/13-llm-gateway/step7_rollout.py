"""Step 7, rollout: a migration in waves, finished only when old keys are revoked."""
WAVES = [("pass-through", 0), ("wave 1", 3), ("wave 2", 15), ("wave 3", 40),
         ("old keys revoked", 40)]


def gate(evals: dict, p99_overhead_ms: float, gateway_cost: float, invoice: float) -> bool:
    accounting_ok = abs(gateway_cost - invoice) <= 0.01 * invoice
    return evals["release"] and p99_overhead_ms < 20 and accounting_ok


def next_wave(current: str, passed: bool) -> str:
    names = [name for name, _ in WAVES]
    if not passed:
        return current
    return names[min(names.index(current) + 1, len(names) - 1)]


def limit_action(observe_only: bool, over_limit: bool) -> str:
    """New limits are logged for a while before they are enforced."""
    if not over_limit:
        return "allow"
    return "allow and log" if observe_only else "throttle"
