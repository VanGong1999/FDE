"""Step 4, ingestion and request path.

    source ─► capture ─► queue (deletes get a fast lane) ─► worker re-reads the source
                                                                 │
                                           registry (decides what is live) ◄┘─► index
    question ─► search index ─► drop anything the registry doesn't call current ─► model
"""
import re
from collections import deque

from common.llm import complete
from step3_data import Row, chunk, digest

NOTHING = "I couldn't find a current document that answers that."


class Pipeline:
    def __init__(self, sources):
        self.sources = {s.name: s for s in sources}
        self.registry = {}                       # doc_id -> Row
        self.index = {}                          # (doc_id, version, n) -> chunk text
        self.cursors = {name: 0 for name in self.sources}
        self.fast, self.normal = deque(), {}     # normal lane: repeats for one document collapse
        self.embedded = 0

    # change capture
    def capture(self):
        for name, source in self.sources.items():
            if not source.has_feed:
                self.sweep(source)
                continue
            for doc_id, kind in source.feed[self.cursors[name]:]:
                self.enqueue(name, doc_id, kind)
            self.cursors[name] = len(source.feed)  # saved only after the messages are queued

    def sweep(self, source):
        """No change feed: list what exists and compare with the registry."""
        listed = source.list_versions()
        for doc_id, version in listed.items():
            row = self.registry.get(doc_id)
            if not row or not row.live or row.version != version:
                self.enqueue(source.name, doc_id, "update")
        for doc_id, row in self.registry.items():
            if row.source == source.name and row.live and doc_id not in listed:
                self.enqueue(source.name, doc_id, "delete")

    def enqueue(self, source_name, doc_id, kind):
        if kind == "delete":
            self.fast.append((source_name, doc_id))
        else:
            self.normal[doc_id] = source_name

    def drain(self):
        while self.fast or self.normal:
            if self.fast:
                source_name, doc_id = self.fast.popleft()
            else:
                doc_id = next(iter(self.normal))
                source_name = self.normal.pop(doc_id)
            self.sync(source_name, doc_id)

    # worker
    def sync(self, source_name, doc_id):
        """Make the index match the source for this id. Safe to run twice, late or out of order."""
        doc = self.sources[source_name].fetch(doc_id)
        row = self.registry.get(doc_id)
        if doc is None:
            if row:
                self.tombstone(doc_id)
            return
        if row and doc.version < row.version:
            return                                # an old copy
        if row and not row.live and doc.version == row.version:
            return                                # a late read can't undo a tombstone
        new_hash = digest(doc.text)
        if row and row.live and row.content_hash == new_hash:
            # Moved or renamed: relabel the chunks, embed nothing.
            for key in [k for k in self.index if k[0] == doc_id and k[1] == row.version]:
                self.index[(doc_id, doc.version, key[2])] = self.index.pop(key)
            row.path, row.version = doc.path, doc.version
            return
        pieces = chunk(doc.text)
        hashes = [digest(p) for p in pieces]
        known = set(row.chunk_hashes) if row else set()
        self.embedded += sum(h not in known for h in hashes)
        for n, piece in enumerate(pieces):        # 1. write version N+1
            self.index[(doc_id, doc.version, n)] = piece
        self.registry[doc_id] = Row(source_name, doc.path, doc.version, new_hash, True, hashes)  # 2. flip
        self.remove_chunks(doc_id, keep=doc.version)                                             # 3. clean up

    def tombstone(self, doc_id):
        """A delete is this one write. The chunks can be removed later."""
        self.registry[doc_id].live = False

    def remove_chunks(self, doc_id, keep=None):
        for key in [k for k in self.index if k[0] == doc_id and k[1] != keep]:
            del self.index[key]

    def compact(self):
        for doc_id, row in self.registry.items():
            if not row.live:
                self.remove_chunks(doc_id)

    # read side
    def is_current(self, doc_id, version) -> bool:
        row = self.registry.get(doc_id)
        return bool(row and row.live and row.version == version)

    def search(self, question: str, top: int = 50) -> list:
        wanted = set(re.findall(r"[a-z0-9]+", question.lower()))
        scored = []
        for (doc_id, version, n), text in self.index.items():
            score = len(wanted & set(re.findall(r"[a-z0-9]+", text.lower())))
            if score >= 2:
                scored.append((score, doc_id, version, n, text))
        scored.sort(key=lambda s: (-s[0], s[1], s[3]))
        # The index is allowed to lag. The registry is not.
        return [{"doc_id": d, "version": v, "text": t} for _, d, v, _, t in scored[:top]
                if self.is_current(d, v)]


def answer(pipeline, question: str) -> dict:
    hits = pipeline.search(question)[:8]
    if not hits:
        return {"text": NOTHING, "sources": []}
    context = "\n\n".join(f"[{h['doc_id']} v{h['version']}] {h['text']}" for h in hits)
    quote = f"{hits[0]['text']} [{hits[0]['doc_id']} v{hits[0]['version']}]"
    text = complete(f"{context}\n\nQuestion: {question}",
                    system="Answer only from the passages, citing the id and version.",
                    offline=lambda _: quote)
    return {"text": text, "sources": [(h["doc_id"], h["version"]) for h in hits]}
