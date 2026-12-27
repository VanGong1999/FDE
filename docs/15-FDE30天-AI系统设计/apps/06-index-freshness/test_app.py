import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import Source, SourceDoc
from step4_request_path import NOTHING, Pipeline, answer
from step5_evals import run_evals
from step6_failures import AnswerCache, NeedsHuman, backup, reconcile, restore
from step7_rollout import Rollout, gate

POLICY = "Travel policy.\n\nStaff may book business class on long flights.\n\nAsk your manager."
QUESTION = "May staff book business class on long flights?"


class RecipeTest(unittest.TestCase):
    def setUp(self):
        self.wiki = Source("wiki")
        self.wiki.put("W-1", "/travel", POLICY)
        self.pipeline = Pipeline([self.wiki])
        self.sync()

    def sync(self):
        self.pipeline.capture()
        self.pipeline.drain()

    def text(self):
        return answer(self.pipeline, QUESTION)["text"]

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["changes_per_day"], 30_000)
        self.assertEqual(n["full_crawl_hours"], 11.1)
        self.assertEqual(n["nightly_rebuild_worst_staleness_hours"], 35)
        self.assertEqual(n["times_over_the_delete_budget"], 420)
        self.assertEqual(n["embedding_usd_per_day"], 13.5)
        self.assertEqual(n["embedding_usd_per_day_with_chunk_hashes"], 3.9)
        self.assertEqual(n["delete_path_seconds"], 71)

    def test_tombstone_hides_a_document_whose_chunks_are_still_indexed(self):
        self.wiki.delete("W-1")
        self.sync()
        self.assertTrue(self.pipeline.index)                 # not compacted yet
        self.assertEqual(self.text(), NOTHING)
        self.pipeline.compact()
        self.assertFalse(self.pipeline.index)

    def test_late_or_repeated_messages_cannot_bring_it_back(self):
        old = SourceDoc("/travel", POLICY, version=1)
        self.wiki.delete("W-1")
        self.sync()
        self.wiki.docs["W-1"] = old                          # a lagging replica answers with the old copy
        self.pipeline.sync("wiki", "W-1")
        self.pipeline.sync("wiki", "W-1")
        self.assertEqual(self.text(), NOTHING)

    def test_deletes_jump_the_queue(self):
        self.pipeline.enqueue("wiki", "W-9", "update")
        self.pipeline.enqueue("wiki", "W-1", "delete")
        self.assertEqual(list(self.pipeline.fast), [("wiki", "W-1")])

    def test_rename_embeds_nothing_and_an_edit_embeds_only_what_changed(self):
        start = self.pipeline.embedded
        self.wiki.move("W-1", "/hr/travel")
        self.sync()
        self.assertEqual(self.pipeline.embedded, start)
        self.assertIn("business class", self.text())
        self.wiki.put("W-1", "/hr/travel", POLICY.replace("manager", "director"))
        self.sync()
        self.assertEqual(self.pipeline.embedded, start + 1)

    def test_shrunk_document_leaves_no_orphan_chunks(self):
        self.wiki.put("W-1", "/travel", "Travel policy.")
        self.sync()
        self.assertEqual(len(self.pipeline.index), 1)

    def test_cached_answer_dies_with_its_source(self):
        cache = AnswerCache(self.pipeline)
        cache.ask(QUESTION)
        self.assertTrue(cache.ask(QUESTION)["from_cache"])
        self.wiki.delete("W-1")
        self.sync()
        self.assertEqual(cache.ask(QUESTION)["text"], NOTHING)

    def test_reconcile_breaker_stops_a_mass_delete(self):
        self.wiki.broken = True
        with self.assertRaises(NeedsHuman):
            reconcile(self.pipeline, self.wiki)
        self.assertIn("business class", self.text())

    def test_restored_backup_replays_tombstones(self):
        snapshot = backup(self.pipeline)
        self.wiki.delete("W-1")
        self.sync()
        restore(self.pipeline, snapshot)
        self.assertEqual(self.text(), NOTHING)

    def test_probes_pass_and_catch_a_broken_pipeline(self):
        self.assertEqual(run_evals()["stale_answers"], 0)

        class IgnoresDeletes(Pipeline):
            def tombstone(self, doc_id):
                pass
        self.assertFalse(run_evals(pipeline_class=IgnoresDeletes)["release"])

    def test_rollout_gate(self):
        self.assertFalse(gate({"stale_answers": 0}, [0.995] * 6, 0.0))
        rollout = Rollout()
        rollout.switch_next(gate({"stale_answers": 0}, [0.995] * 7, 0.0))
        self.assertEqual(rollout.served_by("wiki"), "event pipeline")
        rollout.roll_back("wiki")
        self.assertEqual(rollout.served_by("wiki"), "nightly rebuild")


if __name__ == "__main__":
    unittest.main()
