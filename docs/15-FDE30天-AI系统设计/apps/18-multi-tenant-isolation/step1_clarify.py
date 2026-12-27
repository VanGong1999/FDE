"""Step 1, clarify: what counts as a customer's data, and what must never happen."""
TENANT_DATA = ("documents", "chunks", "embeddings", "summaries", "cached answers",
               "conversation history", "logs", "feedback", "eval examples", "fine-tuned weights")

NEVER = ("put one tenant's data in another tenant's prompt, answer, cache or model",
         "let a request choose its own tenant",
         "carry on when the tenant is unknown")


def must_be_partitioned(store: str, derived_from_customer: bool) -> str:
    """The sorting rule: anything computed from a customer's bytes belongs to that customer."""
    return f"{store}: {'per tenant' if derived_from_customer else 'shared'}"
