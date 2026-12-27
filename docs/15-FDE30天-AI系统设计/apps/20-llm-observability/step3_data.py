"""Step 3, data: the version manifest, the trace, redaction and four tables joined on trace id."""
import hashlib
import json
import re
import sqlite3
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Manifest:
    """Everything that shapes an answer. Its hash is stamped on every trace."""
    prompt: str
    model: str          # the dated snapshot that served the request, never an alias
    index: str
    tools: str

    @property
    def config_id(self) -> str:
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()[:10]


LAST_WEEK = Manifest("prompt-v41", "help-model-0301", "index-17", "billing-schema-3")
THIS_WEEK = Manifest("prompt-v42", "help-model-0412", "index-18", "billing-schema-3")


@dataclass
class Trace:
    id: str
    week: str
    intent: str
    config_id: str
    question: str
    chunks: str
    answer: str
    negative_signal: bool = False   # asked again, asked for a person, opened a ticket


def redact(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]", text)
    text = re.sub(r"\b(?:\d[ -]?){13,16}\b", "[card]", text)
    return re.sub(r"\bACCT-\d+\b", "[account]", text)


class Warehouse:
    """Span metadata, redacted text, scores and feedback, plus the manifest registry."""

    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript("""
            create table traces(id primary key, week, intent, config_id);
            create table payloads(trace_id, text);
            create table scores(trace_id, good, scorer);
            create table feedback(trace_id, signal);
        """)
        self.manifests = {}

    def register(self, manifest: Manifest) -> str:
        self.manifests[manifest.config_id] = manifest
        return manifest.config_id

    def collect(self, t: Trace, store_text: bool = True):
        """The collector: redaction happens here, before anything is written."""
        self.db.execute("insert into traces values(?,?,?,?)", (t.id, t.week, t.intent, t.config_id))
        if store_text:
            text = redact(f"{t.question}\n{t.chunks}\n{t.answer}")
            self.db.execute("insert into payloads values(?,?)", (t.id, text))
        if t.negative_signal:
            self.db.execute("insert into feedback values(?,?)", (t.id, "asked_for_person"))

    def score(self, trace_id: str, good: bool, scorer: str):
        self.db.execute("insert into scores values(?,?,?)", (trace_id, int(good), scorer))

    def quality(self, week: str, intent: str):
        """(good, scored) for one slice."""
        good, n = self.db.execute(
            "select coalesce(sum(good),0), count(*) from scores join traces on id=trace_id "
            "where week=? and intent=?", (week, intent)).fetchone()
        return good, n

    def configs(self, week: str, intent: str) -> list:
        rows = self.db.execute(
            "select distinct config_id from traces where week=? and intent=?", (week, intent))
        return [r[0] for r in rows]

    def untagged(self) -> int:
        """Traces whose config id does not resolve to a manifest."""
        rows = self.db.execute("select config_id from traces").fetchall()
        return sum(1 for (c,) in rows if c not in self.manifests)
