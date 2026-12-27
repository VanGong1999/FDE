"""Step 7, rollout: by tenant, with a zero gate at every stage and a switch per tenant."""
STAGES = ["own company + canaries", "20 design partners", "10% of tenants", "all tenants"]


def gate(canary_hits: int, tenant_check_failures: int) -> bool:
    return canary_hits == 0 and tenant_check_failures == 0


def next_stage(current: str, passed: bool) -> str:
    if not passed:
        return current
    return STAGES[min(STAGES.index(current) + 1, len(STAGES) - 1)]


def enabled(tenant_settings: dict, global_kill: bool = False) -> bool:
    """On only if the tenant's admin turned it on and signed the AI terms."""
    return (not global_kill and tenant_settings.get("admin_enabled", False)
            and tenant_settings.get("signed_ai_terms", False))
