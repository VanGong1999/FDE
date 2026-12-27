"""Step 4, request path: discovery answers go in, a one-page scope comes out, or a refusal.

    answers ─► anything missing? ──yes──► refuse, list the questions to go back with
                    │ no
                    └─► hours ─► rank use cases ─► one page
"""
from step1_clarify import missing
from step2_numbers import first_use_case, hours, rank, value
from step7_rollout import PLAN, WONT_DO


class NotReady(Exception):
    def __init__(self, gaps: list):
        self.gaps = gaps
        super().__init__("Not ready to scope. Go back and ask:\n" +
                         "\n".join(f"- [{kind}] {question}" for kind, question in gaps))


def build_scope(answers: dict) -> str:
    gaps = missing(answers)
    if gaps:
        raise NotReady(gaps)                    # no guessed numbers, ever
    pick = first_use_case(answers)
    if pick is None:
        raise NotReady([("number", "Every idea has a blocker. Which smaller one could a person still decide?")])
    n, h = answers["numbers"], hours(answers["numbers"])
    v = value(answers, pick["hours_saved"])
    later = [f"- {c['name']}: {c['hours_saved']:,} h/month" +
             (f" (not now: {c['blocker']})" if c.get("blocker") else "")
             for c in rank(answers) if c["name"] != pick["name"]]
    return "\n".join([
        f"# Scope: {answers['client']}",
        f"You said \"{answers['their_words']}\" Why now: {answers['why_now']}",
        "",
        "## The problem, in your numbers",
        f"{h['share_of_hours_on_false_positives_pct']}% of case hours ({h['false_positive_hours']:,} "
        f"a month) go to alerts that turn out fine. The team is at {h['capacity_used_pct']}% of capacity.",
        f"If nothing changes: {answers['consequences']['if_nothing_changes']}.",
        "",
        f"## First: {pick['name']}",
        f"Saves about {pick['hours_saved']:,} hours a month ({v['analysts_worth_of_time']} analysts' time), "
        f"worth ${v['time_saved_usd_per_month']:,}, for about ${v['model_usd_per_month']:,} in model cost.",
        f"If the AI is wrong: {answers['consequences']['if_the_ai_is_wrong']}.",
        "",
        "## Success number",
        f"Median time on a false positive from {n['minutes_per_false_positive']} to "
        f"{n['target_minutes_per_false_positive']} minutes, with missed fraud not rising.",
        "",
        "## Not first", *later,
        "",
        "## What we will not do in 90 days", *[f"- {item}" for item in WONT_DO],
        "",
        "## 90-day plan", *[f"- Weeks {weeks}: {what}" for weeks, what in PLAN],
        "",
        "## What we need from you",
        f"- Sponsor: {answers['sponsor']}",
        *[f"- Access to {system}: {owner}" for system, owner in answers["data_owners"].items()],
    ])
