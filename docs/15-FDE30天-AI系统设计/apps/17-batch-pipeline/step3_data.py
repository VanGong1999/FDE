"""Step 3, data: a frozen snapshot, shards, and a manifest that remembers progress."""
import hashlib
import sqlite3

CATEGORIES = {"bottles": "water bottle flask", "shoes": "shoe sneaker boot",
              "lamps": "lamp light bulb", "deals": "top deals offers"}
BRANDS = ("Northwind", "Fabrikam", "Contoso")

SNAPSHOT = {
    "L1": "northwind water bottle 500 ml steel, keeps drinks cold!!",
    "L2": "Fabrikam running shoe size 42 mesh, very light",
    "L3": "Contoso desk lamp 40 cm with USB port",
    "L4": "water bottle 750 ml glass with cork lid",
    "L5": "leather boot size 44, brown",
    "L6": "LED light bulb 9 W warm white",
    "L7": "kids sneaker size 30 with velcro",
    "L8": "",
}


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def shard_of(listing_id: str, shards: int) -> int:
    """By hash of the ID, so each shard is a random sample of the catalogue."""
    return int(hashlib.sha256(listing_id.encode()).hexdigest(), 16) % shards


class Store:
    """Manifest: one row per shard. Staging: one row per (listing, prompt version)."""

    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS manifest(
                shard TEXT PRIMARY KEY, status TEXT, batch_id TEXT, usd REAL);
            CREATE TABLE IF NOT EXISTS staging(
                listing_id TEXT, prompt_version TEXT, status TEXT, category TEXT,
                title TEXT, description TEXT, input_hash TEXT, reason TEXT,
                PRIMARY KEY (listing_id, prompt_version));
        """)

    def mark(self, shard, status, batch_id=None, usd=None):
        self.db.execute(
            "INSERT INTO manifest VALUES(?,?,?,?) ON CONFLICT(shard) DO UPDATE SET "
            "status=excluded.status, batch_id=COALESCE(excluded.batch_id, batch_id), "
            "usd=COALESCE(usd, excluded.usd)",
            (shard, status, batch_id, usd))
        self.db.commit()

    def spent(self) -> float:
        return self.db.execute("SELECT COALESCE(SUM(usd), 0) FROM manifest").fetchone()[0]

    def shard(self, shard):
        return self.db.execute("SELECT status, batch_id FROM manifest WHERE shard=?", (shard,)).fetchone()

    def stage(self, listing_id, version, status, result, source, reason=""):
        """An upsert on the key: writing a result twice leaves one row."""
        self.db.execute("INSERT OR REPLACE INTO staging VALUES(?,?,?,?,?,?,?,?)", (
            listing_id, version, status, result.get("category"), result.get("title"),
            result.get("description"), text_hash(source), reason))
        self.db.commit()

    def done_ids(self, version) -> set:
        rows = self.db.execute("SELECT listing_id FROM staging WHERE prompt_version=?", (version,))
        return {r[0] for r in rows}

    def rows(self, where="1=1", args=()):
        return self.db.execute(
            f"SELECT listing_id, status, category, title, input_hash, reason FROM staging WHERE {where}",
            args).fetchall()
