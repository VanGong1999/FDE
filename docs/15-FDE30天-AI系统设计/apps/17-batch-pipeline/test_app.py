import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import SNAPSHOT, Store
from step4_request_path import BatchAPI, Orchestrator, OverBudget, call_model, validate
from step5_evals import category_accuracy, invented_facts_in_staging, should_stop
from step6_failures import rerun_category
from step7_rollout import load, shown_title

IDS = list(SNAPSHOT)


def run(model=call_model):
    store, api = Store(), BatchAPI(model)
    orchestrator = Orchestrator(store, api)
    orchestrator.run_shard("s0", IDS)
    return store, api, orchestrator


def reply(category, title):
    return json.dumps({"category": category, "title": title, "description": title})


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["per_second_flat_out_7_days"], 827)
        self.assertEqual(n["per_second_over_run_days"], 1_157)
        self.assertEqual(n["days_on_live_api"], 104)
        self.assertEqual(n["usd_mid_model_live"], 3_000_000)
        self.assertEqual(n["usd_plan"], 283_500)
        self.assertEqual(n["reserve_percent"], 29)

    def test_every_listing_ends_with_a_status(self):
        store, _, _ = run()
        self.assertEqual(len(store.rows()), len(IDS))
        self.assertEqual(category_accuracy(store), 1.0)

    def test_invented_fact_never_reaches_staging(self):
        liar = lambda i, source, tier: reply("bottles", "Bottle 900 ml")
        store, _, _ = run(liar)
        self.assertEqual(store.rows("status='rewritten'"), [])
        self.assertEqual(invented_facts_in_staging(store), 0)

    def test_failures_escalate_to_the_mid_model(self):
        def model(i, source, tier):
            return call_model(i, source, tier) if tier == "mid" else "oops"
        store, api, _ = run(model)
        self.assertEqual(len(api.batches), 3)
        self.assertEqual(len(store.rows("status='rewritten'")), 7)

    def test_injected_category_is_rejected(self):
        self.assertTrue(validate(reply("deals", "Boot size 44"), SNAPSHOT["L5"])[1])

    def test_crash_after_submit_does_not_pay_twice(self):
        store, api = Store(), BatchAPI()
        api.submit("s0-v1-try0", [(i, SNAPSHOT[i], "small") for i in IDS if SNAPSHOT[i]])
        Orchestrator(store, api).run_shard("s0", IDS)      # manifest never saw the batch id
        self.assertEqual(len(api.batches), 1)

    def test_only_the_unfinished_requests_are_rerun(self):
        store, api = Store(), BatchAPI()
        api.expire = {"L2"}
        Orchestrator(store, api).run_shard("s0", IDS)
        self.assertEqual([r[0] for r in api.batches["batch-2"][1]], ["L2"])

    def test_writing_twice_leaves_one_row(self):
        store = Store()
        for _ in range(2):
            store.stage("L1", "v1", "rewritten", {"title": "t"}, "x")
        self.assertEqual(len(store.rows()), 1)

    def test_spend_survives_a_restart(self):
        store, api, _ = run()
        spent = store.spent()
        self.assertGreater(spent, 0)
        Orchestrator(store, api).run_shard("s0", IDS)
        self.assertEqual(store.spent(), spent)

    def test_budget_ceiling_stops_the_run(self):
        api = BatchAPI()
        with self.assertRaises(OverBudget):
            Orchestrator(Store(), api, budget_usd=0.0001).run_shard("s0", IDS)
        self.assertEqual(api.batches, {})

    def test_category_rerun_is_narrow(self):
        _, _, orchestrator = run()
        self.assertEqual(sorted(rerun_category(orchestrator, "shoes", "v2")), ["L2", "L5", "L7"])

    def test_seller_edit_is_not_overwritten(self):
        store, _, _ = run()
        catalogue = {i: {"text": t} for i, t in SNAPSHOT.items()}
        catalogue["L3"]["text"] = "edited"
        self.assertEqual(load(store, catalogue)["skipped_edited"], 1)
        self.assertEqual(shown_title(catalogue["L3"], True), "edited")
        self.assertEqual(shown_title(catalogue["L1"], False), SNAPSHOT["L1"])

    def test_stop_rule(self):
        self.assertTrue(should_stop(0.07, 0.03, 0.99))
        self.assertFalse(should_stop(0.04, 0.03, 0.99))


if __name__ == "__main__":
    unittest.main()
