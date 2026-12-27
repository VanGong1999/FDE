"""Step 6, failure modes: every other copy of the text, and a reconcile that must not go wild."""
import copy

from step4_request_path import answer

BREAKER_SHARE = 0.01


class NeedsHuman(Exception):
    pass


def reconcile(pipeline, source, approved: bool = False) -> int:
    """Nightly: compare id lists. Catches dropped events. Returns how many differences it fixed."""
    listed = source.list_versions()
    ours = {i: r.version for i, r in pipeline.registry.items() if r.source == source.name and r.live}
    missing = set(ours) - set(listed)
    if len(missing) > BREAKER_SHARE * len(ours) and not approved:
        # A source rarely loses this much overnight. A broken token is far more likely.
        raise NeedsHuman(f"{source.name}: {len(missing)} of {len(ours)} documents look deleted")
    for doc_id in missing:
        pipeline.tombstone(doc_id)
    changed = [i for i, v in listed.items() if ours.get(i) != v]
    for doc_id in changed:
        pipeline.sync(source.name, doc_id)
    return len(missing) + len(changed)


class AnswerCache:
    """Each cached answer remembers its sources, and is thrown away if any one has changed."""

    def __init__(self, pipeline):
        self.pipeline, self.entries = pipeline, {}

    def ask(self, question: str) -> dict:
        cached = self.entries.get(question)
        if cached and all(self.pipeline.is_current(*s) for s in cached["sources"]):
            return {**cached, "from_cache": True}
        fresh = answer(self.pipeline, question)
        if fresh["sources"]:
            self.entries[question] = fresh
        else:
            self.entries.pop(question, None)
        return {**fresh, "from_cache": False}


def backup(pipeline):
    return copy.deepcopy((pipeline.registry, pipeline.index))


def restore(pipeline, snapshot):
    """Restoring brings deleted documents back, so replay every tombstone before serving."""
    tombstones = [i for i, r in pipeline.registry.items() if not r.live]
    pipeline.registry, pipeline.index = copy.deepcopy(snapshot)
    for doc_id in tombstones:
        if doc_id in pipeline.registry:
            pipeline.tombstone(doc_id)


def identical_copies(pipeline) -> list:
    """Same content under different ids. Report them; deleting is the owner's call."""
    by_hash = {}
    for doc_id, row in pipeline.registry.items():
        if row.live:
            by_hash.setdefault(row.content_hash, []).append(doc_id)
    return [sorted(ids) for ids in by_hash.values() if len(ids) > 1]
