"""Step 4, request path: filtered search, rerank, generate, then check in plain code.

    question + unit model ─► search (model + brand filter) ─► top pages ─► model
                                                                  │
                                      answer ◄── citation and warning check
"""
import re
from dataclasses import dataclass, field

from common.llm import complete
from step3_data import current_pages

SYSTEM = (
    "You help HVAC technicians. Answer only from the pages given. "
    "Write numbered steps and end every step with its page id in square brackets. "
    "Copy any WARNING line exactly. If the pages do not answer, reply: I don't know."
)


@dataclass
class Answer:
    text: str
    pages: list = field(default_factory=list)
    grounded: bool = False     # True only if the code check passed


def search(question: str, unit_model: str, user, top: int = 8) -> list:
    """The access and model filter runs before scoring, so other pages can't leak in."""
    allowed = [p for p in current_pages() if p.model == unit_model and p.brand in user.brands]
    words = set(re.findall(r"[a-z0-9]+", question.lower()))

    def score(page):
        s = len(words & set(re.findall(r"[a-z0-9]+", page.text.lower())))
        return s + (10 if page.fault.lower() in words else 0)

    ranked = sorted(allowed, key=score, reverse=True)
    return [p for p in ranked if score(p) >= 10][:top]


def offline_model(pages):
    """Stand-in for the model: turns each sentence of the best page into a cited step."""
    def run(_prompt):
        page = pages[0]
        sentences = [s.strip() for s in page.text.split(". ") if s.strip()]
        steps = [f"{i}. {s.rstrip('.')}. [{page.id}]" for i, s in enumerate(sentences, 1)]
        return "\n".join(([page.warning] if page.warning else []) + steps)
    return run


def check(text: str, pages: list) -> bool:
    """Every step cites a retrieved page, and its safety warning is there word for word."""
    steps = [line for line in text.splitlines() if re.match(r"\d+\.", line.strip())]
    ids = {p.id for p in pages}
    cited = set()
    for line in steps:
        found = re.findall(r"\[([A-Z]-\d+)\]", line)
        if not found or not set(found) <= ids:
            return False
        cited.update(found)
    warnings_kept = all(p.warning in text for p in pages if p.id in cited and p.warning)
    return bool(steps) and warnings_kept


def show_pages(pages: list) -> str:
    """The safe fallback: the manual itself, with no generated words."""
    return "\n\n".join(f"[{p.id}] {p.warning}\n{p.text}" for p in pages)


def generate(question: str, pages: list) -> str:
    context = "\n\n".join(f"[{p.id}] {p.text}\n{p.warning}" for p in pages)
    return complete(f"{context}\n\nQuestion: {question}", system=SYSTEM, offline=offline_model(pages))


def answer(question: str, unit_model: str, user, model=generate) -> Answer:
    pages = search(question, unit_model, user)
    if not pages:
        return Answer("I don't know. Call the senior technician hotline.")
    text = model(question, pages)
    ids = [p.id for p in pages]
    if not check(text, pages):
        return Answer(show_pages(pages), ids)
    return Answer(text, ids, grounded=True)
