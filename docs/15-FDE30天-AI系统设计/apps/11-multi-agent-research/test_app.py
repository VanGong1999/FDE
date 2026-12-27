import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate, should_split
from step3_data import SOURCES, FindingStore, Source
from step4_request_path import RESEARCH_CUTOFF, check, run
from step5_evals import run_evals
from step6_failures import Admission
from step7_rollout import next_stage


class ResearchTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["minutes_one_agent"], 66)
        self.assertEqual(n["sources_one_agent_reads_in_time"], 22)
        self.assertEqual(n["minutes_six_agents"], 16)
        self.assertEqual(n["input_tokens_per_brief"], 2_207_000)
        self.assertEqual(n["usd_per_brief"], 7.95)
        self.assertEqual(n["tokens_small_question_six_agents"], 570_000)
        self.assertFalse(should_split(3, True))

    def test_invented_quote_is_rejected(self):
        store = FindingStore(SOURCES)
        self.assertIsNone(store.write("northwind", "legal", "x", "No lawsuits.", SOURCES[0].id))

    def test_uncited_or_wrong_sentences_never_ship(self):
        def sloppy(findings):
            return ["The company is a great buy.", f"It earned 999 dollars. [{findings[0].id}]",
                    f"{findings[0].claim} [F999]"]
        brief = run("northwind", writer=sloppy)
        self.assertEqual([s for lines in brief.sections.values() for s in lines], [])
        self.assertTrue(any("removed a sentence" in g for g in brief.not_covered))

    def test_cannot_cite_another_deals_finding(self):
        store = FindingStore(SOURCES)
        run("contoso", store)
        other = store.for_section("contoso", "financials")[0]
        self.assertEqual(check(f"{other.claim} [{other.id}]", "northwind", store),
                         "no such finding")

    def test_empty_workstream_is_listed_not_invented(self):
        brief = run("northwind")
        self.assertIn("legal: not covered, no accessible sources", brief.not_covered)
        self.assertNotIn("legal", brief.sections)

    def test_slow_source_is_skipped(self):
        self.assertIn("financials: skipped a source that took too long",
                      run("northwind").not_covered)

    def test_cutoff_keeps_what_was_already_found(self):
        many = [Source("big", "market", f"Region {i} grew {i} percent.", 1.5) for i in range(20)]
        brief = run("big", sources=many)
        self.assertLessEqual(brief.research_ended_at, RESEARCH_CUTOFF)
        self.assertEqual(len(brief.sections["market"]), 7)
        self.assertIn("market: stopped at the budget with sources unread", brief.not_covered)

    def test_rate_limit_queues_the_sixth_run(self):
        admission = Admission()
        self.assertEqual([admission.request(i) for i in range(6)], [True] * 5 + [False])
        admission.finish(0)
        self.assertIn(5, admission.running)

    def test_evals_and_data_room_sign_off(self):
        self.assertTrue(run_evals()["release"])
        stage = "one deal team, public sources"
        self.assertEqual(next_stage(stage, True), stage)
        self.assertEqual(next_stage(stage, True, ("compliance", "legal", "security")),
                         "one deal team, with data room")


if __name__ == "__main__":
    unittest.main()
