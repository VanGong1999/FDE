"""Step 6, failure modes: every stage has a deadline, and the caller always hears something."""
FIRST_TOKEN_DEADLINE_MS = 600
STILL_CHECKING_S, GIVE_UP_S = 4, 8


def model_turn(primary_first_token_ms: int) -> list:
    """If the first model is silent past its deadline, acknowledge and try a second one."""
    if primary_first_token_ms <= FIRST_TOKEN_DEADLINE_MS:
        return ["reply from primary model"]
    return ["One moment.", "reply from backup model"]


def slow_tool(doctor: str, tool_seconds: float) -> list:
    """What the caller hears while a lookup runs. The filler line promises no result."""
    heard = [f"Let me check times with {doctor}."]
    if tool_seconds > STILL_CHECKING_S:
        heard.append("Still checking.")
    if tool_seconds > GIVE_UP_S:
        heard.append("This is taking too long. Can the front desk call you back?")
    else:
        heard.append("Here is what I found.")
    return heard


class HearingTrouble:
    """Code, not the model, ends the "could you repeat that?" loop."""

    def __init__(self):
        self.failed_fields, self.low_streak = {}, 0

    def should_transfer(self, field: str, understood: bool, confidence: float = 1.0) -> bool:
        if not understood:
            self.failed_fields[field] = self.failed_fields.get(field, 0) + 1
        self.low_streak = self.low_streak + 1 if confidence < 0.5 else 0
        return self.failed_fields.get(field, 0) >= 2 or self.low_streak >= 3
