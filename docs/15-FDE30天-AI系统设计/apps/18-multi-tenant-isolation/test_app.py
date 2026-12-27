import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import Chunk, login, sample_store
from step4_request_path import Assistant
from step5_evals import canary_probes, leak_rate_upper_bound
from step6_failures import Vault, ingest_minutes, make_job, run_job
from step7_rollout import enabled, gate

LAUNCH = {"question": "What is the launch date for the project?"}


class RecipeTest(unittest.TestCase):
    def setUp(self):
        self.assistant = Assistant(sample_store())

    def ask(self, tenant, body=LAUNCH, groups=("everyone",)):
        return self.assistant.handle(login(tenant, "sam", groups), body)

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["scoped_accesses_per_day"], 16_000_000)
        self.assertEqual(n["leaks_per_day_one_layer"], 16)
        self.assertEqual(n["leaks_per_month_two_layers"], 0.00048)
        self.assertEqual(n["years_between_leaks_two_layers"], 174)
        self.assertEqual(n["usd_per_month"], 270_000)

    def test_search_only_sees_own_tenant(self):
        answer = self.ask("globex")["answer"]
        self.assertIn("Heron", answer)
        self.assertNotIn("Falcon", answer)

    def test_request_body_cannot_choose_the_tenant(self):
        self.assertNotIn("Falcon", self.ask("globex", dict(LAUNCH, tenant="acme"))["answer"])

    def test_forged_token_is_rejected(self):
        forged = login("globex", "sam").replace("globex", "acme")
        with self.assertRaises(PermissionError):
            self.assistant.handle(forged, LAUNCH)

    def test_same_question_from_another_tenant_misses_the_cache(self):
        self.ask("acme")
        self.assertTrue(self.ask("acme")["cached"])
        self.assertFalse(self.ask("globex")["cached"])

    def test_permissions_still_apply_inside_a_tenant(self):
        q = {"question": "salary bands"}
        self.assertNotIn("confidential", self.ask("acme", q)["answer"])
        self.assertIn("confidential", self.ask("acme", q, groups=("everyone", "hr"))["answer"])

    def test_tenant_check_catches_a_misfiled_chunk(self):
        self.assistant.store._partitions["globex"].append(Chunk("acme", "Falcon budget project"))
        self.assertNotIn("Falcon", self.ask("globex", {"question": "project budget"})["answer"])
        self.assertEqual(len(self.assistant.pages), 1)
        self.assertIn("switched off", self.ask("globex")["answer"])

    def test_canaries_find_nothing(self):
        self.assertEqual(canary_probes(tenants=5),
                         {"probes": 25, "cross_tenant_hits": 0, "tenant_check_failures": 0})
        self.assertAlmostEqual(leak_rate_upper_bound(300_000), 1e-5)

    def test_jobs_need_a_signed_tenant(self):
        self.assertEqual(run_job(make_job("acme", "reindex"), sample_store()), 1)
        with self.assertRaises(PermissionError):
            run_job(make_job("acme", "reindex").replace("acme", "globex"), sample_store())

    def test_noisy_neighbour_arithmetic(self):
        self.assertEqual(round(ingest_minutes()), 83)
        self.assertEqual(round(ingest_minutes(tenant_share=0.25) / 60, 1), 5.6)

    def test_offboarding_deletes_the_key(self):
        vault = Vault()
        blob = vault.encrypt("acme", "secret")
        self.assertEqual(vault.decrypt("acme", blob), "secret")
        vault.offboard("acme")
        with self.assertRaises(KeyError):
            vault.decrypt("acme", blob)

    def test_gate_and_switch(self):
        self.assertFalse(gate(0, 1))
        self.assertFalse(enabled({"admin_enabled": True}))


if __name__ == "__main__":
    unittest.main()
