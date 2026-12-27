"""Step 6, failure modes: an eval system fails quietly, so watch four numbers."""


def coverage_gaps(traffic: dict, cases: list, min_share=0.02, min_cases=10) -> list:
    """Intents people really ask about that the golden set barely tests."""
    total = sum(traffic.values())
    return sorted(intent for intent, count in traffic.items()
                  if count / total > min_share
                  and sum(c.intent == intent for c in cases) < min_cases)


def tuned_to_the_test(visible_gain: float, holdout_gain: float) -> bool:
    """The visible score climbs but the hidden holdout doesn't."""
    return visible_gain >= 0.02 and holdout_gain < visible_gain / 2


def may_swap_judge(new_judge_recall: float) -> bool:
    """A new judge is its own change: it must pass the human-labelled set first."""
    return new_judge_recall >= 0.90


def override_alarm(overrides: int, blocks: int) -> bool:
    return blocks > 0 and overrides / blocks > 0.2
