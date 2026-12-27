"""Step 3, data: a small warehouse and the semantic layer that says what the words mean.

The model only ever sees METRICS and DIMENSIONS. Row access is enforced by the
database itself: queries may read only the `secure_sales` view. All data is made up.
"""
import sqlite3
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Metric:
    sql: str
    meaning: str
    owner: str = "finance"


METRICS = {
    "net_sales": Metric("SUM(gross - returns - discounts)", "sales minus returns and discounts, before tax"),
    "gross_sales": Metric("SUM(gross)", "sales before returns and discounts, before tax", "merchandising"),
    "return_rate": Metric("ROUND(100.0 * SUM(returns) / SUM(gross), 1)", "returns as a percent of gross sales"),
}
DIMENSIONS = ("store", "region", "category")

STORES = [(1, "Springfield East", "Northwest"), (2, "Springfield West", "Northwest"),
          (3, "Harbor Point", "Northwest"), (4, "Mesa Central", "Southwest")]
SLACK_TO_LOGIN = {"U-NINA": "nina", "U-SAM": "sam", "U-OPS": "olga"}
ACCESS = [("nina", "Northwest"), ("sam", "Southwest"), ("olga", "Northwest"), ("olga", "Southwest")]
TODAY = date(2026, 12, 7)                    # a frozen "today", so expected answers never move
LOADED_THROUGH = date(2026, 12, 6)


class Warehouse:
    def __init__(self):
        self.asker = None
        self.loaded_through = LOADED_THROUGH
        self.db = sqlite3.connect(":memory:")
        self.db.create_function("current_asker", 0, lambda: self.asker)
        self.db.executescript("""
            CREATE TABLE stores(store_id INT, name TEXT, region TEXT);
            CREATE TABLE access(login TEXT, region TEXT);
            CREATE TABLE daily_sales(sale_date TEXT, store_id INT, category TEXT,
                                     gross INT, returns INT, discounts INT);
            CREATE VIEW secure_sales AS
              SELECT d.sale_date, d.category, s.name AS store, s.region, d.gross, d.returns, d.discounts
              FROM daily_sales d JOIN stores s ON s.store_id = d.store_id
              WHERE s.region IN (SELECT region FROM access WHERE login = current_asker());
        """)
        self.db.executemany("INSERT INTO stores VALUES (?,?,?)", STORES)
        self.db.executemany("INSERT INTO access VALUES (?,?)", ACCESS)
        for back in range(1, 22):
            day = (TODAY - timedelta(days=back)).isoformat()
            for store_id, _, _ in STORES:
                self.db.execute("INSERT INTO daily_sales VALUES (?,?,?,?,?,?)",
                                (day, store_id, "grocery", 1000 * store_id, 50 * store_id, 20 * store_id))
        self.db.set_authorizer(self._authorize)

    @staticmethod
    def _authorize(action, table, column, _database, via_view):
        """Read-only, and base tables are reachable only through the secure view."""
        if action in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION):
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ and "secure_sales" in (table, via_view):
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY

    def run(self, login: str, sql: str, params=()) -> list:
        self.asker = login
        try:
            return self.db.execute(sql, params).fetchall()
        finally:
            self.asker = None


def resolve_period(phrase: str, today: date = TODAY):
    """Code turns date words into exact dates. The retailer's week runs Sunday to Saturday."""
    this_week = today - timedelta(days=(today.weekday() + 1) % 7)
    periods = {
        "last_week": (this_week - timedelta(days=7), this_week - timedelta(days=1)),
        "week_before": (this_week - timedelta(days=14), this_week - timedelta(days=8)),
        "yesterday": (today - timedelta(days=1), today - timedelta(days=1)),
    }
    return periods.get(phrase)
