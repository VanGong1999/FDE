"""Step 4, request path: permissions are applied in code before any prompt exists.

    user ─► expand groups ─► search (ACL filter INSIDE the query) ─► rerank
                                                                       │
          answer ◄── citation check ◄── model ◄── recheck with source ◄┘
"""
import re
from dataclasses import dataclass, field

from common.llm import complete
from step1_clarify import NO_RESULT

SYSTEM = ("Answer only from the passages given, in two sentences at most, and put the "
          "passage id in square brackets after each sentence.")
STOP_WORDS = {"the", "a", "an", "is", "are", "of", "to", "on", "our", "what", "from", "for",
              "in", "we", "can", "i", "may", "how", "much", "per", "do", "does"}


@dataclass
class Answer:
    text: str
    sources: list = field(default_factory=list)
    generated: bool = False


def words(text: str) -> set:
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP_WORDS


def search(index, question: str, groups: frozenset, top: int = 50, disabled=frozenset()) -> list:
    """Keyword search where the permission filter is part of the query itself.

    A document the user can't open is never scored and never takes one of the `top` places.
    """
    if not groups:
        return []                                   # no known groups: fail closed
    wanted = words(question)
    index.db.create_function("score", 2, lambda title, text: len(wanted & words(title + " " + text)))
    marks = ",".join("?" * len(groups))
    off = ",".join("?" * len(disabled))
    rows = index.db.execute(
        f"""SELECT doc_id, source, title, text, score(title, text) AS s FROM chunks c
            WHERE EXISTS (SELECT 1 FROM acl WHERE acl.doc_id=c.doc_id AND effect='allow' AND grp IN ({marks}))
              AND NOT EXISTS (SELECT 1 FROM acl WHERE acl.doc_id=c.doc_id AND effect='deny' AND grp IN ({marks}))
              AND source NOT IN ({off})
              AND s >= 2
            ORDER BY s DESC, doc_id LIMIT ?""",
        [*groups, *groups, *disabled, top]).fetchall()
    return [dict(zip(("id", "source", "title", "text", "score"), r)) for r in rows]


def rerank(question: str, hits: list, keep: int = 8) -> list:
    """Stand-in reranker: prefer matches in the title."""
    wanted = words(question)
    return sorted(hits, key=lambda h: h["score"] + len(wanted & words(h["title"])), reverse=True)[:keep]


def recheck(sources, user: str, hits: list) -> list:
    """Ask the source system about the few finalists. An error or timeout drops the document."""
    kept = []
    for hit in hits:
        try:
            if sources.can_open(user, hit["id"]):
                kept.append(hit)
        except Exception:
            pass
    return kept


def offline_model(passages):
    def run(_prompt):
        best = passages[0]
        first = best["text"].split(". ")[0].rstrip(".")
        return f"{first}. [{best['id']}]"
    return run


def generate(question: str, passages: list) -> str:
    context = "\n\n".join(f"[{p['id']}] {p['title']}\n{p['text']}" for p in passages)
    return complete(f"{context}\n\nQuestion: {question}", system=SYSTEM, offline=offline_model(passages))


def cites_only(text: str, passages: list) -> bool:
    cited = set(re.findall(r"\[([A-Z]-\d+)\]", text))
    return bool(cited) and cited <= {p["id"] for p in passages}


def answer(index, user: str, question: str, groups: frozenset, model=generate, disabled=frozenset()) -> Answer:
    hits = rerank(question, search(index, question, groups, disabled=disabled))
    passages = recheck(index.sources, user, hits)
    if not passages:
        return Answer(NO_RESULT)
    ids = [p["id"] for p in passages]
    text = model(question, passages)
    if not cites_only(text, passages):
        return Answer("Documents that may help: " + ", ".join(p["title"] for p in passages), ids)
    return Answer(text, ids, generated=True)
