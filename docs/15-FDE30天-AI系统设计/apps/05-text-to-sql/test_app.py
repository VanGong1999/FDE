import sqlite3
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import Warehouse, resolve_period
from step4_request_path import answer, validate_sql
from step5_evals import run_evals
from step6_failures import Assistant
from step7_rollout import gate


class RecipeTest(unittest.TestCase):
    def setUp(self):
        self.warehouse = Warehouse()

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["questions_per_day"], 3_000)
        self.assertEqual(n["defensible_answers_to_sales_last_week"], 16)
        self.assertEqual(n["chance_a_guessing_model_gets_all_four"], 0.656)
        self.assertEqual(n["llm_usd_per_question"], 0.0165)
        self.assertEqual(n["usd_per_query_raw_table_no_date_filter"], 3.29)
        self.assertEqual(n["usd_per_query_daily_totals"], 0.022)
        self.assertEqual(n["seconds_to_answer"], 4.5)

    def test_answer_states_its_definition_and_dates(self):
        reply = answer(self.warehouse, "U-NINA", "Net sales last week")
        self.assertEqual(reply.rows, [(39060,)])
        for part in ("39,060", "minus returns and discounts", "2026-11-29 to 2026-12-05", "Data through"):
            self.assertIn(part, reply.text)

    def test_database_enforces_row_access(self):
        """Even an unfiltered query only returns the asker's region."""
        rows = self.warehouse.run("sam", "SELECT DISTINCT region FROM secure_sales")
        self.assertEqual(rows, [("Southwest",)])
        self.assertEqual(answer(self.warehouse, "U-NINA", "Net sales last week in Southwest").rows, [])

    def test_database_refuses_base_tables_and_writes(self):
        for sql in ("SELECT * FROM daily_sales", "DELETE FROM daily_sales", "SELECT * FROM access"):
            with self.assertRaises(sqlite3.DatabaseError):
                self.warehouse.run("nina", sql)

    def test_validator(self):
        self.assertIn("table not on the allowed list", validate_sql("SELECT * FROM daily_sales", []))
        no_date = validate_sql("SELECT SUM(gross) FROM secure_sales LIMIT 1", [])
        self.assertEqual(no_date, ["no date filter", "over the scan budget"])

    def test_model_cannot_invent_a_metric_or_inject_sql(self):
        invented = lambda q: {"metric": "profit", "period": "last_week"}
        self.assertEqual(answer(self.warehouse, "U-NINA", "profit", planner=invented).kind, "refuse")
        hostile = lambda q: {"metric": "net_sales", "period": "last_week",
                             "filters": {"region": "x' OR 1=1 --"}}
        self.assertEqual(answer(self.warehouse, "U-NINA", "sales", planner=hostile).kind, "clarify")

    def test_dates_come_from_the_retail_calendar(self):
        self.assertEqual(resolve_period("last_week"), (date(2026, 11, 29), date(2026, 12, 5)))

    def test_half_loaded_day_is_not_reported(self):
        self.warehouse.loaded_through = date(2026, 12, 5)
        self.assertEqual(answer(self.warehouse, "U-NINA", "Sales yesterday").kind, "refuse")

    def test_cache_is_scoped_to_what_the_asker_may_see(self):
        assistant = Assistant(self.warehouse)
        nina = assistant.ask("U-NINA", "Net sales last week")["reply"].rows
        sam = assistant.ask("U-SAM", "Net sales last week")["reply"].rows
        self.assertEqual((nina, sam), ([(39060,)], [(26040,)]))

    def test_evals_and_gate(self):
        scores = run_evals()
        self.assertTrue(scores["release"], scores)
        self.assertFalse(gate({**scores, "access_leaks": 1}, 10))
        self.assertFalse(gate(scores, 9))


if __name__ == "__main__":
    unittest.main()
