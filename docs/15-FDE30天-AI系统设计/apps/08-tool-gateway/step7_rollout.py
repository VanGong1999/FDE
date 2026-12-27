"""Step 7, rollout: widening rings, a gate agreed up front, and three off switches."""
RINGS = [("registry only", 0, "nothing"), ("ring 1", 50, "reads"),
         ("ring 2", 300, "reads and confirmed writes"), ("ring 3", 5_000, "self-service")]
OVERHEAD_BUDGET_MS = 50


def gate(evals: dict, overhead_ms: float) -> bool:
    return evals["release"] and overhead_ms <= OVERHEAD_BUDGET_MS


def next_ring(current: str, passed: bool) -> str:
    names = [ring[0] for ring in RINGS]
    if not passed:
        return current                       # stay put until the gate passes
    return names[min(names.index(current) + 1, len(names) - 1)]


def switch_off(registry, tool=None, domain=None, everything=False):
    """Turn off one tool, every tool one domain's agent uses, or the whole gateway."""
    for name, record in registry.tools.items():
        if everything or name == tool or (domain and name.startswith(domain)):
            record.status = "disabled"
