"""Step 6, failure modes: cost failures are quiet, so each one needs its own alarm."""
from step3_data import build_prompt, cached_share


def prefix_is_stable(render=build_prompt, minimum_chars: int = 100) -> bool:
    """A CI test: two different customers must share the start of the prompt."""
    a = render("Ana", "Monday", ["x"], "How do I export?")
    b = render("Bo", "Tuesday", ["y"], "Where is my order?")
    return cached_share(a, b) * len(b) >= minimum_chars


def alerts(cached_token_share: float, escalation_rate: float) -> list:
    raised = []
    if cached_token_share < 0.7:
        raised.append("prefix cache share dropped: did something change the top of the prompt?")
    if escalation_rate > 0.2:
        raised.append("escalation rate up: is the router sending a new topic to the small model?")
    return raised


def run_batch(items: list, returned: dict, live_call) -> tuple:
    """Anything the batch hasn't returned by its deadline goes through the live path."""
    late = [i for i in items if i not in returned]
    results = dict(returned)
    results.update({i: live_call(i) for i in late})
    return results, late
