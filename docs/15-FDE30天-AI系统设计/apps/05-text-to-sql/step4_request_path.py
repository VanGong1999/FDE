"""Step 4, request path: the model picks a metric and filters. Code does everything else.

    question ─► planner (model) ─► resolver ─► compiler ─► validator ─► warehouse (row access)
                    │ JSON, no SQL     │ ask which one?                      │
                    └──────────────────┴────── reply: digits placed by code ◄┘
"""
import json
import re
from dataclasses import dataclass, field
from datetime import date

from common.llm import complete
from step1_clarify import in_scope
from step2_numbers import BYTES_PER_ROW, CATEGORIES, DAYS_KEPT, STORES as STORE_COUNT
from step3_data import DIMENSIONS, METRICS, SLACK_TO_LOGIN, STORES, resolve_period

SCAN_BUDGET_BYTES = 10**9            # 1 GB: a week of daily totals is 42 MB, all two years is 4.4 GB
NOT_COVERED = "I can't answer that from the defined metrics. I can send it to the analyst queue."


@dataclass
class Reply:
    kind: str                       # answer, clarify or refuse
    text: str
    rows: list = field(default_factory=list)
    query: dict = None
    sql: str = ""


def offline_planner(question):
    def run(_prompt):
        q = question.lower()
        metric = ("return_rate" if "return rate" in q else "gross_sales" if "gross sales" in q
                  else "net_sales" if "sales" in q else None)
        if not metric:
            return json.dumps({"not_covered": True})
        plan = {"metric": metric, "filters": {},
                "period": "yesterday" if "yesterday" in q else "week_before" if "week before" in q
                else "last_week" if "last week" in q else None}
        for dim in DIMENSIONS:
            if f"by {dim}" in q:
                plan["group_by"] = dim
        for region in ("northwest", "southwest"):
            if region in q:
                plan["filters"]["region"] = region
        store = re.search(r"the (\w+) store", q)
        if store:
            plan["filters"]["store"] = store.group(1)
        return json.dumps(plan)
    return run


def make_plan(question: str) -> dict:
    catalog = "\n".join(f"{name}: {m.meaning}" for name, m in METRICS.items())
    system = ('Turn the question into JSON only: {"metric", "group_by", "filters": {}, "period": '
              '"last_week", "week_before" or "yesterday"}, or {"not_covered": true}. Never write SQL.\n'
              f"Metrics:\n{catalog}\nDimensions: {', '.join(DIMENSIONS)}")
    raw = complete(question, system=system, offline=offline_planner(question))
    try:
        plan = json.loads(raw)
        return plan if isinstance(plan, dict) else {"not_covered": True}
    except ValueError:
        return {"not_covered": True}


def resolve(plan: dict):
    """Check every part of the plan. Returns (query, None) or (None, a Reply that stops here)."""
    metric, group_by = plan.get("metric"), plan.get("group_by")
    if plan.get("not_covered") or metric not in METRICS or (group_by and group_by not in DIMENSIONS):
        return None, Reply("refuse", NOT_COVERED)
    if not resolve_period(plan.get("period")):
        return None, Reply("clarify", "Which period: yesterday, last week or the week before?")
    values = {"store": [s[1] for s in STORES], "region": sorted({s[2] for s in STORES}),
              "category": ["grocery"]}
    filters = {}
    for dim, wanted in (plan.get("filters") or {}).items():
        matches = [v for v in values.get(dim, []) if str(wanted).lower() in v.lower()]
        if len(matches) != 1:
            return None, Reply("clarify", f"Which {dim} do you mean by '{wanted}'? {', '.join(matches)}")
        filters[dim] = matches[0]
    return {"metric": metric, "group_by": group_by, "filters": filters, "period": plan["period"]}, None


def compile_sql(query: dict):
    """Names come from our own dictionaries. Anything typed by a person travels as a parameter."""
    start, end = resolve_period(query["period"])
    group = query["group_by"]
    columns = (f"{group}, " if group else "") + METRICS[query["metric"]].sql
    where, params = ["sale_date BETWEEN ? AND ?"], [start.isoformat(), end.isoformat()]
    for dim, value in query["filters"].items():
        where.append(f"{dim} = ?")
        params.append(value)
    sql = f"SELECT {columns} FROM secure_sales WHERE {' AND '.join(where)}"
    if group:
        sql += f" GROUP BY {group} ORDER BY 2 DESC"
    return sql + " LIMIT 100", params


def validate_sql(sql: str, params) -> list:
    """Cheap checks that guard any path SQL could come from, plus a scan budget (a dry run)."""
    problems = []
    if not sql.lstrip().upper().startswith("SELECT") or ";" in sql:
        problems.append("only a single SELECT is allowed")
    if set(re.findall(r"\b(?:FROM|JOIN)\s+(\w+|\()", sql, re.I)) != {"secure_sales"}:
        problems.append("table not on the allowed list")
    dated = "sale_date BETWEEN ? AND ?" in sql
    if not dated:
        problems.append("no date filter")
    if not re.search(r"\bLIMIT \d+$", sql):
        problems.append("no row limit")
    days = DAYS_KEPT
    if dated and len(params) >= 2:
        days = (date.fromisoformat(params[1]) - date.fromisoformat(params[0])).days + 1
    if days * STORE_COUNT * CATEGORIES * BYTES_PER_ROW > SCAN_BUDGET_BYTES:
        problems.append("over the scan budget")
    return problems


def answer(warehouse, slack_user: str, question: str, planner=make_plan, disabled=frozenset()) -> Reply:
    login = SLACK_TO_LOGIN.get(slack_user)
    if not login:
        return Reply("refuse", "I don't know who you are in the company directory.")
    if not in_scope(question):
        return Reply("refuse", NOT_COVERED)
    query, stop = resolve(planner(question))
    if stop:
        return stop
    if query["metric"] in disabled:
        return Reply("refuse", f"{query['metric']} is switched off while its definition is checked.")
    start, end = resolve_period(query["period"])
    if end > warehouse.loaded_through:
        return Reply("refuse", f"That period isn't fully loaded. Data is complete through {warehouse.loaded_through}.")
    sql, params = compile_sql(query)
    if validate_sql(sql, params):
        return Reply("refuse", NOT_COVERED)
    rows = [r for r in warehouse.run(login, sql, params) if r[-1] is not None]
    if not rows:
        return Reply("refuse", "No data there that you have access to.", [], query, sql)
    unit = "%" if query["metric"] == "return_rate" else " USD"
    figures = "; ".join(" ".join([*map(str, r[:-1]), f"{r[-1]:,}{unit}"]) for r in rows)
    meaning = METRICS[query["metric"]].meaning
    filters = ", ".join(f"{k} = {v}" for k, v in query["filters"].items()) or "your regions"
    text = (f"{figures}\n{query['metric']}: {meaning}. {start} to {end}, {filters}. "
            f"Data through {warehouse.loaded_through}.")
    return Reply("answer", text, rows, query, sql)
