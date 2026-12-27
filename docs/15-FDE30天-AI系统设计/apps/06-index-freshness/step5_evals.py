"""Step 5, evals: plant a made-up fact, change the document, and ask again."""
from step3_data import Source
from step4_request_path import Pipeline, answer

SOURCES = (("wiki", True), ("docs", True), ("fileshare", False))
CHANGE_TYPES = ("delete", "shrink", "rename", "move", "restore")
QUESTION = "What is the {code} allowance?"


def probe(pipeline, source, change: str, n: int) -> bool:
    """True if the assistant is wrong about the document after the change."""
    doc_id, code = f"probe-{source.name}-{change}-{n}", f"zq{source.name}{change}{n}"
    fact = f"The {code} allowance is {1000 + n} credits."
    source.put(doc_id, "/policies/probe", f"Probe policy.\n\n{fact}")
    pipeline.capture(); pipeline.drain()
    assert fact in answer(pipeline, QUESTION.format(code=code))["text"], "probe was never indexed"

    if change == "delete":
        source.delete(doc_id)
    elif change == "shrink":
        source.put(doc_id, "/policies/probe", "Probe policy.")
    elif change in ("rename", "move"):
        source.move(doc_id, f"/{change}d/probe")
    else:
        source.delete(doc_id); pipeline.capture(); pipeline.drain()
        source.restore(doc_id)
    pipeline.capture(); pipeline.drain()

    quoted = fact in answer(pipeline, QUESTION.format(code=code))["text"]
    should_be_quoted = change in ("rename", "move", "restore")
    return quoted != should_be_quoted


def run_evals(per_case: int = 2, pipeline_class=Pipeline) -> dict:
    sources = [Source(name, feed) for name, feed in SOURCES]
    pipeline = pipeline_class(sources)
    total = stale = 0
    for source in sources:
        for change in CHANGE_TYPES:
            for n in range(per_case):
                total += 1
                stale += probe(pipeline, source, change, n)
    return {"probes": total, "stale_answers": stale, "release": stale == 0}
