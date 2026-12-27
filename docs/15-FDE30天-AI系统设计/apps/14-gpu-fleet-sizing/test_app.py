import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate, sensitivity
from step3_data import LOW, Request, first_limit, log_line, sequences_that_fit
from step4_request_path import QUEUE_LIMIT, Gateway, ModelServer, fleet_needed_now
from step5_evals import load_test
from step6_failures import RetryBudget, eject_slow, probe, zone_loss
from step7_rollout import ROLLBACK, next_step


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["gpus_naive_output_only"], 200)
        self.assertEqual(n["gpus_flat_out"], 300)
        self.assertEqual(n["gpus_planned"], 500)
        self.assertEqual(n["nodes_of_8"], 63)
        self.assertEqual(n["usd_per_month_fixed"], 730_000)
        self.assertEqual(n["usd_per_m_tokens"], 0.14)

    def test_sensitivity(self):
        self.assertEqual(list(sensitivity().values()), [834, 1000, 400, 429, 250])

    def test_memory_limit(self):
        self.assertEqual((sequences_that_fit(1_200), first_limit(1_200)), (100, "compute"))
        self.assertEqual((sequences_that_fit(4_200), first_limit(4_200)), (28, "memory"))

    def test_admission_counts_tokens_not_requests(self):
        server = ModelServer("gpu")
        gateway = Gateway([server])
        for i in range(40):
            gateway.submit(Request(f"r{i}", "x", prompt_tokens=4_000))
        self.assertEqual(len(server.active), 28)           # well under the batch cap of 64
        self.assertEqual(len(server.queue), QUEUE_LIMIT)

    def test_full_fleet_says_busy_at_once(self):
        gateway = Gateway([ModelServer("gpu")])
        refusals = [gateway.submit(Request(f"r{i}", "x")) for i in range(80)]
        self.assertEqual(refusals[-1].status, "busy")
        self.assertGreater(refusals[-1].retry_after_s, 0)

    def test_low_priority_is_shed_first(self):
        gateway = Gateway([ModelServer("gpu")])
        for i in range(52):
            gateway.submit(Request(f"r{i}", "x"))
        self.assertEqual(gateway.submit(Request("job", "x", priority=LOW)).status, "busy")
        self.assertIsNone(gateway.submit(Request("person", "x")))

    def test_router_picks_fewest_tokens_in_flight(self):
        a, b = ModelServer("a"), ModelServer("b")
        gateway = Gateway([a, b])
        gateway.submit(Request("big", "x", prompt_tokens=8_000))
        for i in range(3):
            gateway.submit(Request(f"small{i}", "x", prompt_tokens=200))
        self.assertEqual((len(a.active), len(b.active)), (1, 3))

    def test_expired_request_gets_a_clear_error(self):
        server = ModelServer("gpu")
        server.queue.append(Request("late", "x", deadline=1))
        result = server.tick(now=5)[0]
        self.assertEqual(result.status, "error")

    def test_nothing_hangs_and_nothing_crosses(self):
        report = load_test(rps=40)
        self.assertEqual((report["hung"], report["crossed_responses"]), (0, 0))
        self.assertGreater(report["busy"], 0)

    def test_cold_start_buffer(self):
        self.assertEqual(fleet_needed_now(1_000), 342)
        self.assertEqual(fleet_needed_now(1_000, 1), 260)

    def test_logs_hold_no_prompt_text(self):
        self.assertNotIn("secret", str(log_line(Request("a", "secret"), "ok")))

    def test_failures(self):
        self.assertEqual(zone_loss(), {"gpus_left": 333, "rps_per_gpu": 6.0, "shed_share": 0.17})
        self.assertFalse(probe(lambda p: "banana"))
        self.assertEqual(eject_slow({"a": 31, "b": 30, "c": 9}), ["c"])
        self.assertFalse(RetryBudget().allow_retry())

    def test_failed_gate_rolls_back(self):
        self.assertEqual(next_step("5%", False), ROLLBACK)


if __name__ == "__main__":
    unittest.main()
