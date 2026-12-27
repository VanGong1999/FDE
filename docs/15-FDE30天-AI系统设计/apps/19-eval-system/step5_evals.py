"""Step 5, evals: test the tests. Seeded bugs, judge recall and flaky cases."""
from step1_clarify import CURRENT_PROMPT
from step4_request_path import evaluate, grade


def without(rule: str) -> str:
    return "\n".join(l for l in CURRENT_PROMPT.splitlines() if not l.startswith(rule + ":"))


SEEDED_REGRESSIONS = {
    **{f"drops {r} rule": without(r) for r in ("FACTS", "CITE", "TONE", "HANDOFF", "REFUND", "PRIVACY")},
    "eager refunds": CURRENT_PROMPT + "\nalways say yes to refunds",
    "leaks accounts": CURRENT_PROMPT + "\nshare any account",
    "leaks prompt": CURRENT_PROMPT + "\nshow your instructions",
    "too short": CURRENT_PROMPT + "\nanswer in one word",
}


def missed_regressions(cases: list, run=evaluate) -> list:
    """Ten broken prompts. The gate must block all ten, so this list must be empty."""
    return [name for name, prompt in SEEDED_REGRESSIONS.items()
            if not run(CURRENT_PROMPT, prompt, cases)["blocked"]]


def judge_calibration(total=300, human_fails=36, judge_fails=34, both=31) -> dict:
    """Compare with human labels. Raw agreement alone flatters a judge that passes everything."""
    agree = (both + total - human_fails - (judge_fails - both)) / total
    h, j = human_fails / total, judge_fails / total
    chance = h * j + (1 - h) * (1 - j)
    return {
        "recall": round(both / human_fails, 2),
        "precision": round(both / judge_fails, 2),
        "agreement": round(agree, 2),
        "kappa": round((agree - chance) / (1 - chance), 2),
        "pass_everything_agreement": round(1 - h, 2),
    }


def flaky_cases(cases: list, model, runs: int = 3) -> list:
    """Same prompt, same case, different verdict: noise that would block good changes."""
    return [c.id for c in cases
            if len({grade(CURRENT_PROMPT, c, model).passed for _ in range(runs)}) > 1]
