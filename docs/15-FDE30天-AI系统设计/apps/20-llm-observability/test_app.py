import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step1_clarify import Complaint, open_questions
from step2_numbers import allocate, estimate
from step3_data import LAST_WEEK, THIS_WEEK, Trace, Warehouse
from step4_request_path import Exporter, run_week, score
from step5_evals import QUOTAS, fire_drill, release_gate
from step6_failures import ab_rollback, alerts
from step7_rollout import next_stage


class RecipeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wh = Warehouse()
        for week, manifest in (("last", LAST_WEEK), ("this", THIS_WEEK)):
            score(cls.wh, run_week(cls.wh, week, manifest), QUOTAS)

    def test_a_vague_complaint_has_open_questions(self):
        self.assertEqual(len(open_questions(Complaint())), 3)
        self.assertEqual(open_questions(Complaint("wrong answers", "billing", "Tuesday")), [])

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["scored_per_side_to_see_3_points"], 2400)
        self.assertEqual(n["scored_per_side_to_see_5_points"], 900)
        self.assertEqual(n["scored_per_side_to_see_1_point"], 21000)
        self.assertEqual(n["judge_everything_usd_per_day"], 5625)
        self.assertEqual(n["judge_sample_usd_per_day"], 112.5)
        self.assertEqual(n["sample_share_of_serving_bill_pct"], 0.9)
        self.assertEqual(allocate()["api"], 604)
        self.assertEqual(allocate()["billing"], 1488)

    def test_text_is_redacted_before_it_is_written(self):
        wh = Warehouse()
        wh.collect(Trace("t1", "w", "billing", "c", "card 4111 1111 1111 1111", "", "mail a@b.example"))
        stored = wh.db.execute("select text from payloads").fetchone()[0]
        self.assertNotIn("4111", stored)
        self.assertNotIn("a@b.example", stored)

    def test_score_text_can_be_discarded(self):
        wh = Warehouse()
        run_week(wh, "w", LAST_WEEK, requests=200, store_text=False)
        self.assertEqual(wh.db.execute("select count(*) from payloads").fetchone()[0], 0)

    def test_full_buffer_drops_and_counts(self):
        wh, exporter = Warehouse(), Exporter(capacity=50)
        run_week(wh, "w", LAST_WEEK, exporter, requests=200)
        self.assertEqual(exporter.dropped, 150)

    def test_only_the_billing_slice_alerts_with_the_changed_versions(self):
        found = alerts(self.wh, "last", "this")
        self.assertEqual([a["intent"] for a in found], ["billing"])
        self.assertEqual(set(found[0]["changed"]), {"prompt", "model", "index"})

    def test_ab_rollback_names_the_one_cause(self):
        self.assertEqual(ab_rollback("billing", LAST_WEEK, THIS_WEEK)["cause"], "index")

    def test_untagged_trace_blocks_paging(self):
        self.assertEqual(self.wh.untagged(), 0)
        drill = fire_drill()
        self.assertTrue(release_gate(drill, 0.9))
        self.assertFalse(release_gate(dict(drill, untagged_traces=1), 0.9))
        self.assertFalse(release_gate(drill, 0.8))

    def test_noisy_alerts_stay_in_shadow(self):
        stage = next_stage("alerts in shadow", untagged=0, judge_agreement=0.9, false_alarms_per_week=3)
        self.assertEqual(stage, "alerts in shadow")


if __name__ == "__main__":
    unittest.main()
