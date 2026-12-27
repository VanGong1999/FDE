import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.llm import ModelDown
from step2_numbers import estimate
from step3_data import Scheduler
from step4_request_path import TurnManager, clauses, end_of_turn
from step5_evals import latency, run_gates
from step6_failures import HearingTrouble, model_turn, slow_tool
from step7_rollout import Switchboard, next_stage


def verified(scheduler, name="Ana Silva", born="1961-03-02"):
    agent = TurnManager(scheduler)
    agent.verify(name, born)
    return agent


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["sequential_ms"], 2_350)
        self.assertEqual(n["their_finish_times_ms"], 1_750)
        self.assertEqual(n["their_first_output_ms"], 460)
        self.assertEqual(n["streamed_ms"], 760)
        self.assertEqual(n["p95_turn_ms"], 1_060)
        self.assertEqual(n["calls_at_once_at_peak"], 45)
        self.assertEqual(n["usd_per_day"], 528)

    def test_voice_starts_before_the_model_finishes(self):
        produced = []

        def tokens():
            for word in ["Sure,", "we", "open", "at", "eight."]:
                produced.append(word)
                yield word

        self.assertEqual(next(clauses(tokens())), "Sure,")
        self.assertEqual(produced, ["Sure,"])

    def test_unfinished_sentence_does_not_end_the_turn(self):
        self.assertFalse(end_of_turn("my date of birth is", 2_000))
        self.assertFalse(end_of_turn("March second", 400, expecting_digits=True))
        self.assertTrue(end_of_turn("When are you open", 200))

    def test_barge_in_trims_history_to_what_was_heard(self):
        agent = TurnManager(Scheduler())
        list(agent.reply("When are you open?"))
        self.assertTrue(agent.barge_in("wait", words_played=2))
        self.assertEqual(agent.history[-1], ("agent", "Sure, we"))
        self.assertEqual(agent.queued_audio, [])

    def test_mm_hm_is_not_an_interruption(self):
        agent = TurnManager(Scheduler())
        list(agent.reply("When are you open?"))
        self.assertFalse(agent.barge_in("mm-hm", 2))

    def test_nothing_is_booked_without_a_yes(self):
        scheduler = Scheduler()
        agent = verified(scheduler)
        agent.propose("Dr. Okafor")
        self.assertEqual(scheduler.bookings, {})
        agent.confirm("hmm")
        self.assertEqual(scheduler.bookings, {})

    def test_interrupting_does_not_undo_a_booking(self):
        scheduler = Scheduler()
        agent = verified(scheduler)
        agent.propose("Dr. Okafor")
        agent.confirm("yes")
        agent.barge_in("wait, make it Friday", 1)
        self.assertEqual(len(scheduler.bookings), 1)

    def test_stale_cache_cannot_double_book(self):
        scheduler = Scheduler()
        a, b = verified(scheduler), verified(scheduler, "Tom Reed", "1990-11-20")
        a.propose("Dr. Okafor")
        b.propose("Dr. Okafor")
        a.confirm("yes")
        self.assertIn("just taken", b.confirm("yes"))
        self.assertEqual(list(scheduler.bookings.values()), ["P1"])

    def test_gates_are_all_zero(self):
        self.assertTrue(run_gates()["release"])
        self.assertEqual(latency(), {"server_logs_ms": 660, "caller_hears_ms": 760})

    def test_model_outage_transfers_the_call(self):
        def down(_):
            raise ModelDown("timeout")
        agent = TurnManager(Scheduler(), model=down)
        agent.safe_reply("When are you open?")
        self.assertTrue(agent.transferred)

    def test_failures(self):
        self.assertEqual(model_turn(900)[0], "One moment.")
        self.assertEqual(len(slow_tool("Dr. Lee", 9)), 3)
        trouble = HearingTrouble()
        self.assertFalse(trouble.should_transfer("dob", False))
        self.assertTrue(trouble.should_transfer("dob", False))

    def test_rollout(self):
        self.assertEqual(next_stage("daytime overflow", False), "daytime overflow")
        board = Switchboard()
        board.agent_on.add("north")
        self.assertEqual(board.route("north", "front desk"), "front desk")
        self.assertEqual(board.route("south"), "front desk")


if __name__ == "__main__":
    unittest.main()
