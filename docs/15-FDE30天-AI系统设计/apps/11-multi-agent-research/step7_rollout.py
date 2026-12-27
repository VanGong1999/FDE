"""Step 7, rollout: backtest, one team on public sources, then the data room."""
STAGES = ["backtest on 30 past deals", "one deal team, public sources",
          "one deal team, with data room", "whole firm"]


def gate(evals: dict, share_on_time: float) -> bool:
    return evals["release"] and share_on_time >= 0.95


def next_stage(current: str, passed: bool, signed_off=()) -> str:
    if not passed:
        return current
    target = STAGES[min(STAGES.index(current) + 1, len(STAGES) - 1)]
    if "data room" in target and not {"compliance", "legal", "security"} <= set(signed_off):
        return current                      # the data room needs other people's yes
    return target
