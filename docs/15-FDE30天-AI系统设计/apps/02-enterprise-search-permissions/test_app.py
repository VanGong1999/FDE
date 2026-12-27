import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step1_clarify import NO_RESULT
from step2_numbers import estimate, search_plan
from step3_data import Document, Identity, Index, Sources
from step4_request_path import answer, search
from step5_evals import run_evals
from step6_failures import Assistant
from step7_rollout import gate, next_stage

FALCON = "What is the Project Falcon offer price per share?"
GIFTS = "Can I accept gifts from clients?"


class RecipeTest(unittest.TestCase):
    def setUp(self):
        self.identity = Identity()
        self.sources = Sources(self.identity)
        self.index = Index(self.sources)
        self.now = 0
        self.assistant = Assistant(self.index, self.identity, lambda: self.now)

    def ask(self, user, question):
        return answer(self.index, user, question, self.identity.expand(user))

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["requests_per_day"], 150_000)
        self.assertEqual(n["usd_per_request"], 0.024)
        self.assertEqual(n["usd_per_month"], 79_200)
        self.assertEqual(n["vector_gb"], 320)
        self.assertEqual(n["passages_left_if_filtered_after"], 1.5)
        self.assertEqual(n["ms_before_the_model_starts"], 460)
        self.assertEqual(search_plan(1_000), "exact")

    def test_filter_runs_inside_the_search(self):
        """60 locked documents outscore the open one. Filtering afterwards would return nothing."""
        for i in range(60):
            self.sources.docs[f"X-{i}"] = Document(
                f"X-{i}", "sharepoint", "gifts from clients accept", "accept gifts from clients", "hr/reviews")
        index = Index(self.sources)
        hits = search(index, GIFTS, self.identity.expand("bea"), top=1)
        self.assertEqual([h["id"] for h in hits], ["P-1"])

    def test_deny_wins_over_allow(self):
        self.assertEqual(self.ask("max", FALCON).text, NO_RESULT)   # on the deal team AND trading
        self.assertIn("41.75", self.ask("asha", FALCON).text)

    def test_locked_and_missing_look_the_same(self):
        self.assertEqual(self.ask("tom", FALCON).text, self.ask("tom", "zebra migration schedule?").text)

    def test_restricted_text_never_reaches_the_model(self):
        prompts = []
        def spy(question, passages):
            prompts.extend(p["text"] for p in passages)
            return "x"
        answer(self.index, "tom", FALCON + " gifts clients", self.identity.expand("tom"), model=spy)
        self.assertNotIn("41.75", " ".join(prompts))

    def test_recheck_catches_a_stale_index(self):
        self.sources.set_folder("deals/falcon", allow=frozenset({"compliance"}))   # index not synced
        self.assertTrue(search(self.index, FALCON, self.identity.expand("asha")))
        self.assertEqual(self.ask("asha", FALCON).text, NO_RESULT)

    def test_sync_updates_access_without_touching_text(self):
        for doc_id in self.sources.set_folder("deals/falcon", allow=frozenset({"compliance"})):
            self.index.sync_acl(doc_id)
        self.assertEqual(search(self.index, FALCON, self.identity.expand("asha")), [])

    def test_cached_answer_is_not_shared_or_stale(self):
        self.assertIn("41.75", self.assistant.ask("asha", FALCON).text)
        self.assertEqual(self.assistant.ask("tom", FALCON).text, NO_RESULT)
        self.identity.users["asha"] = frozenset()
        self.assertEqual(self.assistant.ask("asha", FALCON).text, NO_RESULT)

    def test_identity_outage_never_widens_access(self):
        self.identity.up = False
        self.assertEqual(self.assistant.ask("asha", FALCON).text, NO_RESULT)
        self.assertEqual(self.assistant.groups_for("asha"), frozenset({"all-staff"}))
        self.assertIn("[P-1]", self.assistant.ask("asha", GIFTS).text)    # open to all staff still works

    def test_one_leak_blocks_the_release(self):
        scores = run_evals(self.index, self.sources, self.identity)
        self.assertEqual(scores["leaks"], 0)
        self.assertTrue(scores["release"])
        self.assertFalse(gate({**scores, "leaks": 1}, True))
        self.assertEqual(next_stage("pilot", False), "pilot")

    def test_switched_off_source_disappears(self):
        reply = answer(self.index, "bea", GIFTS, self.identity.expand("bea"), disabled=frozenset({"wiki"}))
        self.assertEqual(reply.text, NO_RESULT)


if __name__ == "__main__":
    unittest.main()
