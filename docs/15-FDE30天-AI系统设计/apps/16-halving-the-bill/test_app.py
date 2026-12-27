import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.llm import ModelDown
from step2_numbers import baseline, estimate, ladder
from step3_data import STABLE_PREFIX, build_prompt
from step4_request_path import Gateway, Request
from step5_evals import cache_leak_test, half_width_paired, half_width_separate, paired_gate
from step6_failures import prefix_is_stable, run_batch
from step7_rollout import growth_report, levers_for

QUESTION = "How do I export my data?"


def down(*_):
    raise ModelDown("rate limited")


class RecipeTest(unittest.TestCase):
    def test_bill_breakdown(self):
        b = baseline()
        self.assertEqual(b["total"], 400_000)
        self.assertEqual(b["input"], 312_500)
        self.assertEqual(b["repeated_prefix"], 148_800)

    def test_ladder(self):
        self.assertEqual(list(ladder().values()), [110_900, 30_000, 33_600, 13_200, 48_900])
        self.assertEqual(estimate()["net_saving"], 228_600)
        self.assertEqual(estimate()["percent_cut"], 57)

    def test_stable_text_comes_first(self):
        self.assertTrue(prefix_is_stable())
        broken = lambda name, date, chunks, q: f"{date} {name}\n{STABLE_PREFIX}{q}"
        self.assertFalse(prefix_is_stable(broken))
        self.assertTrue(build_prompt("Ana", "Monday", [], "?").startswith(STABLE_PREFIX))

    def test_same_question_is_served_from_cache(self):
        gateway = Gateway()
        self.assertEqual(gateway.handle(Request("acme", QUESTION))[1], "small")
        self.assertEqual(gateway.handle(Request("acme", "how do i export my data"))[1], "response cache")

    def test_cache_does_not_cross_tenants_or_kb_versions(self):
        gateway = Gateway()
        gateway.handle(Request("acme", QUESTION))
        self.assertNotEqual(gateway.handle(Request("globex", QUESTION))[1], "response cache")
        gateway.kb_version = "kb-2"
        self.assertNotEqual(gateway.handle(Request("acme", QUESTION))[1], "response cache")

    def test_account_data_is_never_cached(self):
        self.assertEqual(cache_leak_test(per_tenant=20),
                         {"personal_cache_writes": 0, "personal_cache_hits": 0})

    def test_bad_small_answer_escalates(self):
        gateway = Gateway(small=lambda p, c: "No idea.")
        self.assertEqual(gateway.handle(Request("acme", QUESTION))[1], "escalated")

    def test_small_model_down_fails_over_to_large(self):
        self.assertEqual(Gateway(small=down).handle(Request("acme", QUESTION))[1], "large")
        self.assertEqual(Gateway(small=down, large=down).handle(Request("acme", QUESTION))[1], "handoff")

    def test_eval_precision(self):
        self.assertEqual(round(half_width_separate(), 1), 3.7)
        self.assertEqual(round(half_width_paired(), 1), 1.1)
        self.assertFalse(paired_gate([True] * 100, [False] * 2 + [True] * 98))

    def test_late_batch_items_go_live(self):
        results, late = run_batch(["a", "b"], {"a": 1}, lambda i: 2)
        self.assertEqual((results, late), ({"a": 1, "b": 2}, ["b"]))

    def test_switch_and_growth(self):
        self.assertEqual(levers_for("support", "u1", {"batch"}, {"support"}), set())
        held = sum(not levers_for("support", f"user-{i}", {"batch"}, set()) for i in range(2_000))
        self.assertTrue(60 < held < 140)
        report = growth_report(400_000, estimate()["new_bill"])
        self.assertEqual(report["invoice_after_growth"], 223_000)
        self.assertEqual(report["invoice_without_changes"], 520_000)


if __name__ == "__main__":
    unittest.main()
