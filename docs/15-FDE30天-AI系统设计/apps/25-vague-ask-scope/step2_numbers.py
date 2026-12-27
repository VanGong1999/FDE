"""Step 2, numbers: where the hours go, and which use case touches most of them."""


def hours(numbers: dict) -> dict:
    n = numbers
    capacity = n["analysts"] * n["working_days_per_month"] * n["case_hours_per_day"]
    false_positives = round(n["alerts_per_month"] * n["false_positive_rate"])
    real = n["alerts_per_month"] - false_positives
    fp_hours = false_positives * n["minutes_per_false_positive"] / 60
    real_hours = real * n["minutes_per_real_fraud"] / 60
    return {
        "capacity_hours": round(capacity),
        "false_positives": false_positives,
        "real_cases": real,
        "false_positive_hours": round(fp_hours),
        "real_fraud_hours": round(real_hours),
        "capacity_used_pct": round((fp_hours + real_hours) / capacity * 100),
        "share_of_hours_on_false_positives_pct": round(fp_hours / (fp_hours + real_hours) * 100),
    }


def rank(answers: dict) -> list:
    """Every candidate with the hours it saves a month, biggest first."""
    h = hours(answers["numbers"])
    volume = {"false_positive": h["false_positives"], "real_fraud": h["real_cases"]}
    scored = [dict(c, hours_saved=round(volume[c["applies_to"]] * c["minutes_saved"] / 60))
              for c in answers["candidates"]]
    return sorted(scored, key=lambda c: c["hours_saved"], reverse=True)


def first_use_case(answers: dict):
    """The biggest one that has no blocker: a person still decides and it fits 90 days."""
    return next((c for c in rank(answers) if not c.get("blocker")), None)


def value(answers: dict, hours_saved: float) -> dict:
    n, costs = answers["numbers"], answers["costs"]
    analyst_month = n["working_days_per_month"] * n["case_hours_per_day"]
    return {
        "analysts_worth_of_time": round(hours_saved / analyst_month),
        "time_saved_usd_per_month": round(hours_saved * costs["analyst_usd_per_hour"]),
        "model_usd_per_month": round(n["alerts_per_month"] * costs["model_usd_per_alert"]),
    }
