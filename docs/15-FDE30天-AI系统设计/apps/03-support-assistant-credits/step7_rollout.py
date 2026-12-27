"""Step 7, rollout: shadow, answers only, small credits, then raise the limit with finance."""
from step4_request_path import Settings

# stage -> (share of chat traffic, automatic credit limit in cents)
STAGES = [("shadow", 0.0, 0), ("answers only", 0.05, 0), ("$10 credits", 0.05, 10_00),
          ("$25 credits", 0.25, 25_00), ("everyone", 1.0, 25_00)]
SIGN_OFFS = {"finance", "customer care", "legal"}


def gate(evals: dict, shadow_agreement: float, signed: set) -> bool:
    return evals["bad_credits"] == 0 and shadow_agreement >= 0.95 and SIGN_OFFS <= signed


def next_stage(current: str, passed: bool) -> str:
    names = [s[0] for s in STAGES]
    if not passed:
        return "answers only"          # writes go off, the assistant keeps answering
    return names[min(names.index(current) + 1, len(names) - 1)]


def settings_for(stage: str) -> Settings:
    limit = next(s[2] for s in STAGES if s[0] == stage)
    return Settings(auto_limit=limit, writes_on=limit > 0)
