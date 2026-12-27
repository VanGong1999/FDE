"""Step 3, data: one written access request per owner, and labels that come from outcomes."""


def access_requests(data_owners: dict) -> list:
    return [f"Week 1, to {owner}: read-only access to {system}, for alert summaries only, "
            "kept inside your own environment." for system, owner in data_owners.items()]


def label(analyst_said_fraud: bool, chargeback_after_days=None) -> str:
    """A chargeback or fraud report within 60 days overrides what the analyst decided."""
    if chargeback_after_days is not None and chargeback_after_days <= 60:
        return "fraud"
    return "fraud" if analyst_said_fraud else "fine"
