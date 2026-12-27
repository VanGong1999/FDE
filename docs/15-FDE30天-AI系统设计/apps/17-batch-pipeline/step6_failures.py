"""Step 6, failure modes: always redo the smallest thing."""


def missing(shard_ids: list, store, version: str) -> list:
    """The re-run set is a difference: every ID in the shard minus those with a result."""
    return sorted(set(shard_ids) - store.done_ids(version))


def rerun_category(orchestrator, category: str, new_version: str) -> list:
    """A prompt bug in one category: redo only its listings, under a new prompt version."""
    ids = [row[0] for row in orchestrator.store.rows("category=?", (category,))]
    orchestrator.run_shard(f"fix-{category}", ids, new_version)
    return ids
