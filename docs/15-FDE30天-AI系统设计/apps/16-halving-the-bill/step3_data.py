"""Step 3, data: the usage log, the shape of a prompt, and the response cache key."""
import os
import re

STABLE_PREFIX = ("You are the support assistant. Follow the refund and privacy policies. "
                 "Cite the help article you used. Tools: search_help, order_status.\n")


def build_prompt(customer: str, date: str, chunks: list, question: str) -> str:
    """Provider caches match from the first token, so everything that changes goes last."""
    context = "\n".join(chunks)
    return f"{STABLE_PREFIX}Context:\n{context}\nDate: {date}\nCustomer: {customer}\nQuestion: {question}"


def cached_share(previous: str, prompt: str) -> float:
    """Share of `prompt` a prefix cache could reuse after `previous`."""
    return len(os.path.commonprefix([previous, prompt])) / len(prompt)


def trim(chunks_with_scores: list, keep: int = 4) -> list:
    return [text for text, _ in sorted(chunks_with_scores, key=lambda c: c[1], reverse=True)[:keep]]


def cache_key(tenant: str, language: str, kb_version: str, question: str) -> tuple:
    normalised = " ".join(re.findall(r"[a-z0-9]+", question.lower()))
    return (tenant, language, kb_version, normalised)


class UsageLog:
    """One row per call, tagged by feature, so the bill can be split."""

    def __init__(self):
        self.rows = []

    def add(self, feature, route, input_tokens, output_tokens):
        self.rows.append(dict(feature=feature, route=route,
                              input_tokens=input_tokens, output_tokens=output_tokens))

    def count(self, route):
        return sum(r["route"] == route for r in self.rows)
