import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step1_clarify import EXAMPLE, missing
from step2_numbers import first_use_case, hours, rank, value
from step3_data import label
from step4_request_path import NotReady, build_scope
from step5_evals import ALERT, check_summary, summarise
from step6_failures import readout_week
from step7_rollout import decision


class RecipeTest(unittest.TestCase):
    def refused_for(self, change) -> set:
        answers = copy.deepcopy(EXAMPLE)
        change(answers)
        with self.assertRaises(NotReady) as caught:
            build_scope(answers)
        return {kind for kind, _ in caught.exception.gaps}

    def test_numbers(self):
        h = hours(EXAMPLE["numbers"])
        self.assertEqual(h["capacity_hours"], 17_160)
        self.assertEqual(h["false_positive_hours"], 13_680)
        self.assertEqual(h["real_fraud_hours"], 3_000)
        self.assertEqual(h["capacity_used_pct"], 97)
        self.assertEqual(h["share_of_hours_on_false_positives_pct"], 82)
        v = value(EXAMPLE, 4_560)
        self.assertEqual(v, {"analysts_worth_of_time": 32, "time_saved_usd_per_month": 273_600,
                             "model_usd_per_month": 1_728})

    def test_picks_the_biggest_idea_without_a_blocker(self):
        self.assertEqual(first_use_case(EXAMPLE)["hours_saved"], 4_560)
        self.assertGreater(rank(EXAMPLE)[0]["hours_saved"], 4_560)      # bigger, but blocked
        writeup = next(c for c in rank(EXAMPLE) if c["name"].startswith("draft"))
        self.assertEqual(writeup["hours_saved"], 600)

    def test_complete_answers_give_one_page(self):
        self.assertEqual(missing(EXAMPLE), [])
        page = build_scope(EXAMPLE)
        for text in ("82%", "4,560", "from 12 to 8", "will not do", "security team"):
            self.assertIn(text, page)
        self.assertLess(len(page.splitlines()), 50)

    def test_refuses_without_a_number(self):
        self.assertEqual(self.refused_for(lambda a: a["numbers"].pop("alerts_per_month")), {"number"})
        self.assertEqual(self.refused_for(
            lambda a: a["numbers"].update(minutes_per_false_positive="a while")), {"number"})

    def test_refuses_without_an_owner(self):
        self.assertEqual(self.refused_for(lambda a: a.update(sponsor="TBD")), {"owner"})
        self.assertEqual(self.refused_for(
            lambda a: a["data_owners"].update({"customer profile": ""})), {"owner"})

    def test_refuses_without_a_cost(self):
        self.assertEqual(self.refused_for(lambda a: a["costs"].clear()), {"cost"})

    def test_refuses_without_a_consequence(self):
        self.assertEqual(self.refused_for(
            lambda a: a["consequences"].pop("if_the_ai_is_wrong")), {"consequence"})

    def test_summary_may_not_invent_or_decide(self):
        self.assertEqual(check_summary(summarise(ALERT), ALERT), [])
        self.assertEqual(len(check_summary("Likely fine, spent $20.", ALERT)), 3)

    def test_outcomes_beat_opinions(self):
        self.assertEqual(label(False, 30), "fraud")
        self.assertEqual(label(False, 90), "fine")

    def test_day_90(self):
        self.assertEqual(readout_week(weeks_access_is_late=3), 15)
        self.assertEqual(decision(4, 4, False, 0), "expand to everyone")
        self.assertEqual(decision(4, 4, True, 0), "stop and fix")


if __name__ == "__main__":
    unittest.main()
