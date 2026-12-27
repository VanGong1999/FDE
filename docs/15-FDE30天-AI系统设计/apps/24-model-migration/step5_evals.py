"""Step 5, evals: old against new on the same request, one verdict per prompt."""
import json
import re

from common.llm import complete
from step3_data import Prompt
from step4_request_path import Router, call_model


def contract_failure(prompt: Prompt, output: str) -> str:
    """Code checks for anything with a shape. Returns '' if the contract holds."""
    if prompt.labels and output not in prompt.labels:
        return "label not in the fixed set"
    if prompt.json_keys:
        try:
            if set(json.loads(output)) != set(prompt.json_keys):
                return "wrong JSON keys"
        except (ValueError, TypeError):
            return "not valid JSON"
    if len(output.split()) > prompt.max_words:
        return "too long"
    return ""


def offline_judge(prompt_text: str) -> str:
    """Stand-in judge: prefers the answer that keeps more words from the request."""
    request, a, b = re.match(r"Request: (.*)\nA: (.*)\nB: (.*)", prompt_text, re.S).groups()
    wanted = set(request.lower().split())
    score_a, score_b = (len(wanted & set(x.lower().rstrip(".").split())) for x in (a, b))
    return "A" if score_a > score_b else "B" if score_b > score_a else "tie"


def judge_model(prompt_text: str) -> str:
    return complete(prompt_text, system="Which answer is better? Reply A, B or tie.",
                    offline=offline_judge).strip()


def judge_pair(request: str, old: str, new: str, judge=judge_model) -> str:
    """Shown twice with the sides swapped. A win counts only if it survives the swap."""
    first = judge(f"Request: {request}\nA: {old}\nB: {new}")
    second = judge(f"Request: {request}\nA: {new}\nB: {old}")
    if (first, second) == ("B", "A"):
        return "new"
    if (first, second) == ("A", "B"):
        return "old"
    return "tie"


def replay(router: Router, prompt_id: str, judge=judge_model, max_net_loss: float = 0.1) -> dict:
    prompt = router.registry[prompt_id]
    failures, results = [], []
    for case in prompt.cases:
        old = call_model(prompt, router.pins[prompt_id]["old"], case)
        new = call_model(prompt, router.pins[prompt_id]["new"], case)
        if contract_failure(prompt, new):
            failures.append(contract_failure(prompt, new))
        elif prompt.grader == "judge":
            results.append(judge_pair(case, old, new, judge))
        elif prompt.grader == "code" and old != new:
            failures.append("differs from the old answer")
    net_loss = (results.count("old") - results.count("new")) / len(prompt.cases)
    if failures or net_loss > max_net_loss:
        verdict = "fix"
    else:
        verdict = "review" if prompt.grader == "person" else "pass"
    router.verdicts[prompt_id] = verdict
    return {"prompt": prompt_id, "verdict": verdict, "failures": sorted(set(failures))}


def person_signs(router: Router, prompt_id: str, owner: str, ok: bool):
    if owner != router.registry[prompt_id].owner:
        raise PermissionError("only the owning team signs the verdict")
    router.verdicts[prompt_id] = "pass" if ok else "fix"
