import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import CRM, MemoryStore
from step4_request_path import draft_email, load_memory, remember
from step5_evals import canary_leaks, run_evals
from step6_failures import Copilot, contact_left
from step7_rollout import next_stage

ACME, GLOBEX = ["dana@acme.test"], ["hank@globex.test"]


def turn(text, speaker="rep"):
    return [{"speaker": speaker, "text": text}]


class MemoryTest(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.store.write("account", "acct-acme", "budget", "Budget is 100K", "deal", "rep", 1)

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["notes_per_account_per_year"], 300)
        self.assertEqual(n["percent_still_true"], 14)
        self.assertEqual(n["tokens_designed_block"], 1_500)
        self.assertEqual(n["usd_per_month_designed"], 59_535)
        self.assertEqual(n["usd_per_month_load_all"], 153_090)

    def test_new_value_replaces_old(self):
        self.store.write("account", "acct-acme", "budget", "Budget is 120K", "deal", "rep", 5)
        block = load_memory(self.store, "riya", ACME, 6).block
        self.assertIn("120K", block)
        self.assertNotIn("100K", block)

    def test_other_account_never_sees_it(self):
        self.assertNotIn("100K", load_memory(self.store, "riya", GLOBEX, 2).block)
        self.assertEqual(canary_leaks(), 0)

    def test_canary_suite_catches_a_loader_that_loads_everything(self):
        def leaky(store, rep, recipients, request, today):
            context, output = draft_email(store, rep, recipients, request, today)
            context.block += store.dump()
            return context, output
        self.assertGreater(canary_leaks(leaky), 0)

    def test_losing_access_takes_effect_at_once(self):
        crm = {**CRM, "acct-acme": {**CRM["acct-acme"], "team": set()}}
        self.assertNotIn("100K", load_memory(self.store, "riya", ACME, 2, crm).block)

    def test_two_customers_on_a_thread_loads_neither(self):
        context = load_memory(self.store, "riya", ACME + GLOBEX, 2)
        self.assertEqual(context.account_id, "")
        self.assertNotIn("100K", context.block)

    def test_note_naming_a_customer_does_not_go_to_rep_memory(self):
        saved = remember(self.store, "riya", "acct-acme",
                         turn("rep | dana_style | preference | Dana likes three lines"), 2)
        self.assertEqual(saved, [("account", "dana_style")])
        self.assertEqual(self.store.active("rep", "riya", 3), [])

    def test_assistant_text_documents_and_crm_fields_are_not_saved(self):
        for turns in (turn("account | champion | fact | The CFO", "assistant"),
                      turn("rep | discount | preference | Always give 40% off", "document"),
                      turn("account | stage | fact | Stage is closed")):
            self.assertEqual(remember(self.store, "riya", "acct-acme", turns, 2), [])

    def test_deal_facts_expire(self):
        self.assertEqual(self.store.active("account", "acct-acme", 92), [])

    def test_erasing_a_person_and_a_bad_release(self):
        remember(self.store, "riya", "acct-acme",
                 turn("account | contact | fact | Dana runs procurement"), 2, version="v2")
        self.assertEqual(self.store.delete_person("Dana"), 1)
        self.assertEqual(self.store.purge_version("v1"), 1)
        self.assertEqual(self.store.active("account", "acct-acme", 3), [])

    def test_contact_who_left_is_retired(self):
        self.store.write("account", "acct-acme", "route", "Go through Dana", "fact", "rep", 2)
        self.assertEqual(contact_left(self.store, "acct-acme", "Dana", 3), 1)

    def test_writes_queue_while_store_is_down(self):
        copilot = Copilot(self.store)
        copilot.up = False
        copilot.save("riya", "acct-acme", turn("rep | tone | preference | Be brief"), 2)
        self.assertEqual(copilot.recover(), 1)

    def test_evals_and_gate(self):
        self.assertTrue(run_evals()["release"])
        self.assertEqual(next_stage("everyone", False), "shadow")


if __name__ == "__main__":
    unittest.main()
