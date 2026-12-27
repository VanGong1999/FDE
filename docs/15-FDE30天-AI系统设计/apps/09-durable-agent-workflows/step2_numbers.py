"""Step 2, numbers: how many steps fail on a normal night, and what a blind retry costs."""
INVOICES = 4_000
RULE_SHARE = 0.70
RULE_STEPS, AGENT_STEPS = 9, 19
ERP_CALLS_EACH, ERP_CALLS_PER_SECOND = 6, 2
STEP_SUCCESS = 0.999
AGENT_MATCHES = 600                   # agent invoices that end in a payment
AVERAGE_INVOICE_USD = 6_000
LOST_REPLY_SHARE = 0.25               # failed payment calls that had in fact arrived
MODEL_CALLS, TOKENS_IN, TOKENS_OUT = 8, 6_000, 400
PRICE_IN_PER_M, PRICE_OUT_PER_M = 3.00, 15.00    # example prices
WORKING_DAYS = 22


def estimate() -> dict:
    by_rule = round(INVOICES * RULE_SHARE)
    by_agent = INVOICES - by_rule
    steps = by_rule * RULE_STEPS + by_agent * AGENT_STEPS
    payments = by_rule + AGENT_MATCHES
    paid_twice_a_night = payments * (1 - STEP_SUCCESS) * LOST_REPLY_SHARE
    per_invoice = MODEL_CALLS * (TOKENS_IN * PRICE_IN_PER_M
                                 + TOKENS_OUT * PRICE_OUT_PER_M) / 1_000_000
    return {
        "steps_per_night": steps,
        "erp_hours_per_night": round(INVOICES * ERP_CALLS_EACH / ERP_CALLS_PER_SECOND / 3600, 2),
        "failed_steps_per_night": round(steps * (1 - STEP_SUCCESS)),
        "clean_night_chance_at_9999": round(0.9999 ** steps, 4),
        "payments_per_night": payments,
        "usd_paid_per_night": payments * AVERAGE_INVOICE_USD,
        "usd_resent_by_restart_at_60pct": round(payments * 0.6) * AVERAGE_INVOICE_USD,
        "double_payments_per_month": round(paid_twice_a_night * WORKING_DAYS),
        "usd_double_paid_per_month": round(paid_twice_a_night * WORKING_DAYS
                                           * AVERAGE_INVOICE_USD),
        "usd_model_per_month": round(per_invoice * by_agent * WORKING_DAYS),
    }
