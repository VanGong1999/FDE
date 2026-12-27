import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import SAMPLES, Field
from step4_request_path import Calibrator, ClaimsSystem, Pipeline, extract
from step5_evals import run_evals
from step6_failures import declare_surge, run_queue
from step7_rollout import next_review_rate

DOC = {d.id: d for d in SAMPLES}


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["model_usd_per_day"], 1_975)
        self.assertEqual(n["all_vision_usd_per_month"], 135_000)
        self.assertEqual(n["reviews_per_person_per_day"], 260)
        self.assertEqual(n["reviewers_for_7pct"], 54)
        self.assertEqual(n["reviewers_to_review_everything"], 769)
        self.assertEqual(n["escaped_rate_of_auto_approved"], 0.0042)
        self.assertEqual(n["reviewers_needed_in_a_3x_surge"], 162)

    def test_only_clean_documents_are_written(self):
        pipeline = Pipeline()
        results = {d.id: pipeline.process(d) for d in SAMPLES}
        self.assertEqual(results, {"DOC-1": "written", "DOC-2": "written", "DOC-3": "review",
                                   "DOC-4": "review", "DOC-5": "review"})

    def test_disagreeing_readers_and_invented_values_are_caught(self):
        pipeline = Pipeline()
        pipeline.process(DOC["DOC-3"])
        pipeline.process(DOC["DOC-4"])
        self.assertTrue(any(r.startswith("amount") for r in pipeline.review["DOC-3"][2]))
        self.assertTrue(any(r.startswith("date_of_loss") for r in pipeline.review["DOC-4"][2]))

    def test_writer_refuses_an_invalid_record(self):
        record = extract(DOC["DOC-1"])
        record["amount"] = Field("9999.00", 3)               # not what the page says
        with self.assertRaises(ValueError):
            ClaimsSystem().write(DOC["DOC-1"], record)

    def test_crash_after_write_does_not_create_a_second_record(self):
        class CrashOnce(ClaimsSystem):
            crashed = False
            def write(self, doc, record):
                new = super().write(doc, record)
                if not self.crashed:
                    self.crashed = True
                    raise ConnectionError("died before acknowledging")
                return new
        pipeline = Pipeline(CrashOnce())
        run_queue(pipeline, [DOC["DOC-1"]])
        self.assertEqual(pipeline.claims.count(), 1)

    def test_same_file_by_email_and_post_is_one_claim(self):
        pipeline = Pipeline()
        pipeline.process(DOC["DOC-1"])
        self.assertEqual(pipeline.process(replace(DOC["DOC-1"], id="DOC-1b", sender="email")), "duplicate")
        self.assertEqual(pipeline.claims.count(), 1)

    def test_poison_document_goes_to_dead_letter(self):
        def broken(doc):
            raise RuntimeError("corrupt file")
        pipeline = Pipeline(extractor=broken)
        self.assertEqual(run_queue(pipeline, [DOC["DOC-1"]]), ["DOC-1"])

    def test_calibrator_is_monotonic_and_reports_observed_accuracy(self):
        c = Calibrator([(0.5, False), (0.5, True), (0.9, True), (0.9, True)])
        self.assertEqual((c.probability(0.5), c.probability(0.9), c.probability(0.1)), (0.5, 1.0, 0.0))

    def test_evals_pass_with_nothing_missing(self):
        scores = run_evals()
        self.assertEqual((scores["missing"], scores["escaped_error_rate"]), (0, 0.0))
        self.assertTrue(scores["release"])

    def test_review_rate_moves_only_on_audit_evidence(self):
        self.assertEqual(next_review_rate(1.00, [0.001] * 13, True), 1.00)
        self.assertEqual(next_review_rate(1.00, [0.001] * 14, True), 0.30)
        self.assertEqual(next_review_rate(0.07, [0.001] * 14 + [0.02], True), 1.00)
        with self.assertRaises(PermissionError):
            declare_surge("")


if __name__ == "__main__":
    unittest.main()
