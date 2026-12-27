"""Step 4, request path: answer first, export traces on the side, sample, then score.

    request ─► assistant ─► answer to user
                   └─► bounded buffer ─► collector (redacts) ─► warehouse
                                              sampler ─► code checks + judge ─► scores
"""
import re

from common.llm import complete
from step2_numbers import INTENTS
from step3_data import Manifest, Trace

GOOD_PERCENT = {intent: 85 for intent in INTENTS}
GOOD_PERCENT["billing"] = 84
JUDGE_VERSION = "judge-v3"


class Exporter:
    """A bounded buffer: when it is full, spans are dropped and counted. It never blocks."""

    def __init__(self, capacity: int = 100_000):
        self.capacity, self.buffer, self.dropped = capacity, [], 0

    def offer(self, trace: Trace):
        if len(self.buffer) >= self.capacity:
            self.dropped += 1
        else:
            self.buffer.append(trace)

    def drain(self, warehouse, store_text: bool = True):
        for trace in self.buffer:
            warehouse.collect(trace, store_text)
        self.buffer = []


def assistant(i: int, week: str, intent: str, manifest: Manifest) -> Trace:
    """A made-up RAG assistant. The planted bug: index-18 splits the billing price table."""
    broken_index = intent == "billing" and manifest.index == "index-18"
    good = (i * 37) % 100 < (71 if broken_index else GOOD_PERCENT[intent])
    price = 10 + i % 7
    chunks = f"Plan price: ${price}." if good else "Plan price: see the table (cut off)."
    answer = f"The price is ${price}." if good else f"The price is ${price + 90}."
    return Trace(f"{week}-{intent}-{i}", week, intent, manifest.config_id,
                 f"What does my {intent} plan cost?", chunks, answer, negative_signal=not good and i % 5 == 0)


def run_week(warehouse, week: str, manifest: Manifest, exporter=None, requests: int = 10_000,
             store_text: bool = True) -> list:
    warehouse.register(manifest)
    exporter = exporter or Exporter()
    traces = [assistant(i, week, intent, manifest)
              for intent, share in INTENTS.items() for i in range(round(requests * share))]
    for t in traces:
        exporter.offer(t)
    exporter.drain(warehouse, store_text)
    return traces


def sample(traces: list, quotas: dict) -> list:
    """A random-looking but repeatable sample per intent (decided after the trace is complete)."""
    picked = []
    for intent, quota in quotas.items():
        slice_ = sorted((t for t in traces if t.intent == intent), key=lambda t: hash_order(t.id))
        picked += slice_[:quota]
    return picked


def hash_order(text: str) -> int:
    value = 2166136261
    for byte in text.encode():
        value = ((value ^ byte) * 16777619) % (1 << 32)
    return value


def code_check(t: Trace) -> bool:
    """Free check run on everything: every price in the answer appears in a retrieved chunk."""
    return set(re.findall(r"\$\d+", t.answer)) <= set(re.findall(r"\$\d+", t.chunks))


def offline_judge(t: Trace):
    return lambda _prompt: "good" if code_check(t) else "bad"


def model_judge(t: Trace) -> bool:
    """One judge call. This is the design's only model call on the scoring side."""
    reply = complete(f"Chunks: {t.chunks}\nQuestion: {t.question}\nAnswer: {t.answer}",
                     system="Reply 'good' if every claim is supported by the chunks, else 'bad'.",
                     offline=offline_judge(t))
    return reply.strip().lower().startswith("good")


def score(warehouse, traces: list, quotas: dict, judge=code_check):
    """Score the sample. The bulk simulation uses the stand-in so a live run stays cheap."""
    for t in sample(traces, quotas):
        warehouse.score(t.id, judge(t), JUDGE_VERSION)
