import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import BATCH_KEY, CHAT_KEY, STRICT_KEY, build_config
from step4_request_path import Gateway
from step5_evals import run_evals
from step6_failures import LogPipeline, push_config
from step7_rollout import gate


class GatewayTest(unittest.TestCase):
    def setUp(self):
        self.gw = Gateway()

    def ask(self, key=CHAT_KEY, alias="chat-large", prompt="hi", now=0):
        return self.gw.handle(key, alias, prompt, now)

    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["million_tokens_per_minute"], 11.3)
        self.assertEqual(n["usd_per_month"], 900_000)
        self.assertEqual(n["one_provider_down_min"], 216)
        self.assertEqual(n["two_providers_down_min"], 1.1)
        self.assertEqual(n["gateway_999_down_min"], 43)
        self.assertEqual(n["three_sync_dependencies_down_min"], 86)
        self.assertEqual(n["percent_of_A_that_can_fail_over"], 36)

    def test_falls_back_when_a_provider_is_down(self):
        self.gw.providers["A"].failing = 503
        reply = self.ask()
        self.assertEqual((reply.status, reply.served_by), (200, "B/b-large"))

    def test_never_falls_back_to_an_unapproved_model(self):
        self.gw.providers["A"].failing = 503
        self.assertEqual(self.ask(STRICT_KEY).status, 503)
        self.assertEqual(self.gw.providers["B"].calls, 0)

    def test_bad_request_is_not_retried(self):
        self.gw.providers["A"].failing = 400
        self.assertEqual(self.ask().status, 400)
        self.assertEqual(self.gw.providers["B"].calls, 0)

    def test_open_breaker_skips_the_provider_then_closes(self):
        self.gw.providers["A"].failing = 503
        for _ in range(10):
            self.ask()
        self.assertEqual(self.gw.providers["A"].calls, 3)
        self.gw.providers["A"].failing = None
        self.assertEqual(self.ask(now=31).served_by, "A/a-large")

    def test_retries_are_capped(self):
        for provider in self.gw.providers.values():
            provider.failing = 503
        for i in range(50):
            self.ask(now=i * 31)                    # breaker has reset each time
        self.assertEqual(self.gw.retries, 10)

    def test_one_team_cannot_throttle_another(self):
        statuses = [self.ask(BATCH_KEY, "batch", "x" * 4_000).status for _ in range(30)]
        self.assertIn(429, statuses)
        self.assertEqual(self.ask().status, 200)

    def test_batch_budget_is_a_hard_stop(self):
        self.gw.spend["evals"] = 5.0
        self.assertEqual(self.ask(BATCH_KEY, "batch").status, 402)

    def test_logs_are_redacted_and_private(self):
        self.ask(prompt="card 4111 1111 1111 1111")
        logs = LogPipeline()
        logs.drain(self.gw)
        self.assertNotIn("4111", str(logs.stored))
        self.assertEqual(logs.read(self.gw, BATCH_KEY), [])

    def test_bad_config_is_rejected(self):
        good = self.gw.config
        self.assertTrue(push_config(self.gw, replace(build_config(), prices={})))
        self.assertIs(self.gw.config, good)

    def test_evals_and_gate(self):
        scores = run_evals()
        self.assertTrue(scores["release"])
        self.assertFalse(gate(scores, 12, gateway_cost=880_000, invoice=900_000))


if __name__ == "__main__":
    unittest.main()
