"""Step 1, clarify: the target, the baseline, and one signed quality margin per feature."""
from dataclasses import dataclass

TARGET_SAVING_USD = 200_000


@dataclass(frozen=True)
class Agreement:
    feature: str
    metric: str
    margin_points: float       # how much worse is acceptable, at 95% confidence
    can_wait_hours: bool       # True means it may use the half-price batch lane


AGREEMENTS = {a.feature: a for a in (
    Agreement("support", "resolved without a person", 1.0, False),
    Agreement("drafts", "how much the agent edits the draft", 1.0, False),
    Agreement("tagging", "agreement with human labels", 1.0, False),
    Agreement("summaries", "reviewer rating", 1.0, True),
)}
