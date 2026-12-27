"""Step 4, request path: response cache, then small model, then a check, then the large one.

    app ─► gateway (tag) ─► response cache ──hit──► answer
                              │ miss
                              ▼
                  router ─► small model ─► check ──fail──► large model
"""
from dataclasses import dataclass

from common.llm import ModelDown, complete
from step3_data import UsageLog, build_prompt, cache_key, trim

SYSTEM = "Answer the support question from the context. Cite the article id in brackets."
SIMPLE_INTENTS = {"how_to", "order_status"}


@dataclass
class Request:
    tenant: str
    question: str
    intent: str = "how_to"
    account_data: str = ""        # anything loaded from this customer's account
    language: str = "en"
    chunks: tuple = (("[A1] Export data from Settings, then Export.", 0.9),)


def offline_model(chunks):
    return lambda prompt: chunks[0]


def call_small(prompt, chunks):
    return complete(prompt, system=SYSTEM, offline=offline_model(chunks))


def call_large(prompt, chunks):
    return complete(prompt, system=SYSTEM, offline=offline_model(chunks))


def check(text: str, request: Request) -> bool:
    """Signals from outside the model: retrieval was strong and the answer cites what it got."""
    ids = [c.split("]")[0] + "]" for c, _ in request.chunks if c.startswith("[")]
    return max(s for _, s in request.chunks) >= 0.5 and any(i in text for i in ids)


class Gateway:
    def __init__(self, small=call_small, large=call_large, kb_version="kb-1"):
        self.small, self.large, self.kb_version = small, large, kb_version
        self.cache, self.log = {}, UsageLog()

    def handle(self, request: Request) -> tuple:
        """Returns (answer, route)."""
        key = cache_key(request.tenant, request.language, self.kb_version, request.question)
        shareable = not request.account_data           # personal answers never touch the cache
        if shareable and key in self.cache:
            self.log.add("support", "response cache", 0, 0)
            return self.cache[key], "response cache"

        chunks = trim(list(request.chunks))
        prompt = build_prompt(request.account_data or "anonymous", "today", chunks, request.question)
        answer, route = self._generate(prompt, chunks, request)
        if shareable and check(answer, request):
            self.cache[key] = answer
        self.log.add("support", route, len(prompt) // 4, len(answer) // 4)
        return answer, route

    def _generate(self, prompt, chunks, request):
        try:
            if request.intent in SIMPLE_INTENTS:
                try:
                    answer = self.small(prompt, chunks)
                    if check(answer, request):
                        return answer, "small"
                    return self.large(prompt, chunks), "escalated"
                except ModelDown:
                    pass                               # fail towards quality, at a known cost
            return self.large(prompt, chunks), "large"
        except ModelDown:
            return "I can't answer right now. A person will follow up.", "handoff"
