"""Step 3, data: source systems, and the registry with one row per document.

The registry is keyed by the source's stable id, never by path, so a rename is
an update and not a second document.
"""
import hashlib
from dataclasses import dataclass, field


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def chunk(text: str) -> list:
    """Split on paragraphs, so editing one section leaves the other chunks unchanged."""
    return [p.strip() for p in text.split("\n\n") if p.strip()]


@dataclass
class SourceDoc:
    path: str
    text: str
    version: int = 1
    deleted: bool = False


class Source:
    """A document system in memory. `has_feed=False` behaves like a file share."""

    def __init__(self, name: str, has_feed: bool = True):
        self.name, self.has_feed = name, has_feed
        self.docs, self.feed = {}, []
        self.broken = False              # e.g. an expired token that returns an empty list

    def _event(self, doc_id, kind):
        if self.has_feed:
            self.feed.append((doc_id, kind))

    def put(self, doc_id, path, text):
        old = self.docs.get(doc_id)
        self.docs[doc_id] = SourceDoc(path, text, old.version + 1 if old else 1)
        self._event(doc_id, "update")

    def move(self, doc_id, path):
        self.docs[doc_id].path = path
        self.docs[doc_id].version += 1
        self._event(doc_id, "update")

    def delete(self, doc_id):
        self.docs[doc_id].deleted = True
        self._event(doc_id, "delete")

    def restore(self, doc_id):
        self.docs[doc_id].deleted = False
        self.docs[doc_id].version += 1
        self._event(doc_id, "update")

    def fetch(self, doc_id):
        doc = self.docs.get(doc_id)
        return None if doc is None or doc.deleted else doc

    def list_versions(self) -> dict:
        if self.broken:
            return {}
        return {i: d.version for i, d in self.docs.items() if not d.deleted}


@dataclass
class Row:
    source: str
    path: str
    version: int
    content_hash: str
    live: bool = True
    chunk_hashes: list = field(default_factory=list)
