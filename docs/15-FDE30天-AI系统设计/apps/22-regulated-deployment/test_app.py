import sqlite3
import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.llm import ModelDown
from step2_numbers import estimate
from step3_data import VISIT
from step4_request_path import RecordSystem, Signature, build, draft
from step5_evals import (PrivateNetwork, eval_checker, is_major_edit, phrase_leaks_to_log,
                         writes_without_signature_succeed)
from step6_failures import visit_ends
from step7_rollout import SIGN_OFFS, pilot_gate


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["visits_per_day"], 21_600)
        self.assertEqual(n["audio_hours_per_day"], 5_400)
        self.assertEqual(n["gpu_usd_per_month"], 17_280)
        self.assertEqual(n["minutes_saved_per_clinician_day"], 65)
        self.assertEqual(n["hours_saved_per_day"], 1_296)
        self.assertEqual(n["minutes_per_clinician_day_without_links"], 36)
        self.assertEqual(n["break_even_major_edits_pct"], 71)
        self.assertEqual(n["break_even_without_links_pct"], 60)
        self.assertEqual(n["audit_events_per_day"], 259_200)

    def test_record_refuses_unsigned_forged_or_altered_notes(self):
        service = build()
        self.assertEqual(writes_without_signature_succeed(), 0)
        service.sign_and_file(VISIT, "note", "dr.rivera", "PT-100")
        forged = Signature("dr.rivera", "ENC-1", "abc", "0" * 64)
        with self.assertRaises(PermissionError):
            service.record.write("ENC-1", "different note", forged)

    def test_signature_cannot_be_reused_on_changed_text(self):
        captured = []

        class Spy(RecordSystem):
            def write(self, encounter, text, signature=None):
                super().write(encounter, text, signature)
                captured.append(signature)

        service = build()
        service.record = Spy(service._key)
        service.sign_and_file(VISIT, "note", "dr.rivera", "PT-100")
        with self.assertRaises(PermissionError):
            service.record.write("ENC-1", "note, edited later", replace(captured[0]))

    def test_wrong_clinician_or_wrong_patient_cannot_sign(self):
        for clinician, patient in (("dr.other", "PT-100"), ("dr.rivera", "PT-999")):
            with self.assertRaises(PermissionError):
                build().sign_and_file(VISIT, "note", clinician, patient)

    def test_invented_facts_are_caught_and_real_ones_kept(self):
        self.assertEqual(eval_checker(), {"traps_missed": 0, "good_claims_rejected": 0})

    def test_empty_section_says_not_discussed(self):
        claims = [c for c in draft(VISIT) if c.section != "exam"]
        note, _ = build().prepare(VISIT, claims)
        self.assertIn("EXAM: not discussed", note)

    def test_logs_hold_no_text_and_cannot_be_rewritten(self):
        self.assertFalse(phrase_leaks_to_log())
        service = build()
        service.audit.add("a", "b", "c")
        with self.assertRaises(sqlite3.DatabaseError):
            service.audit.db.execute("delete from events")

    def test_retention_and_patient_deletion(self):
        service = build()
        service.store.put("audio", VISIT, "x")
        service.store.put("transcript", VISIT, "y")
        service.store.purge(today=7)
        self.assertEqual([k for k, _ in service.store.items], ["transcript"])
        service.store.forget_patient("PT-100")
        self.assertEqual(service.store.items, {})

    def test_no_internet_and_no_blocking_care(self):
        with self.assertRaises(ConnectionError):
            PrivateNetwork().connect("example.com")

        def down(_):
            raise ModelDown("timeout")
        self.assertIn("as you normally would", visit_ends(build(), VISIT, down))

    def test_gate_and_edit_rate(self):
        self.assertTrue(is_major_edit("MEDICATIONS: 500 mg", "MEDICATIONS: 850 mg"))
        self.assertFalse(pilot_gate(0.30, 0, set(SIGN_OFFS)))
        self.assertFalse(pilot_gate(0.20, 0, {"compliance"}))


if __name__ == "__main__":
    unittest.main()
