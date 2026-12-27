"""Step 6, failure modes: quiet dependencies, floating aliases and prompts that still fail late."""
import json

from step3_data import is_dated_snapshot


def downstream_parser(output: str) -> int:
    """Another team's code that reads the model's output. Run it on replay outputs too."""
    return json.loads(output)["order"]


def deploy_allowed(model_id: str) -> bool:
    return is_dated_snapshot(model_id)


def late_plan(verdicts: dict, days_left: int) -> dict:
    """Near the retirement date, a prompt that still fails moves to a tested fallback."""
    failing = sorted(i for i, v in verdicts.items() if v != "pass")
    if not failing:
        return {}
    action = "move to a fallback model that passes its replay" if days_left <= 14 else "fix and replay"
    return {prompt_id: action for prompt_id in failing}
