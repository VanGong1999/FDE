"""Step 7, rollout: turn writing on before reading, with a switch for each."""
from dataclasses import dataclass


@dataclass
class Stage:
    name: str
    reps: int
    writes: str          # "review table", "explicit only" or "all"
    reads: bool


STAGES = [Stage("shadow", 0, "review table", False),
          Stage("pilot, explicit memory", 100, "explicit only", True),
          Stage("pilot, background extraction", 100, "all", True),
          Stage("1,000 reps", 1_000, "all", True),
          Stage("everyone", 3_000, "all", True)]


def gate(evals: dict, precision: float, widened_scope: int) -> bool:
    return evals["release"] and precision >= 0.95 and widened_scope == 0


def next_stage(current: str, passed: bool) -> str:
    names = [s.name for s in STAGES]
    if not passed:
        return "shadow"
    return names[min(names.index(current) + 1, len(names) - 1)]
