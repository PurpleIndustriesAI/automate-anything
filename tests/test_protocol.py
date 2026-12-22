from pathlib import Path
import sys
import unittest
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from protocol_reference import QUESTION_IDS, Receipt, decide, guide_mode, intake


class IntakeTests(unittest.TestCase):
    def test_clear_task_asks_nothing(self):
        self.assertEqual(intake(["authority", "input"], ["authority", "input"]).questions, ())

    def test_priority_and_duplicate_inputs(self):
        r = intake(["output", "destination", "authority", "destination"], ["output"])
        self.assertEqual(r.questions, ("authority", "destination"))

    def test_one_batch_at_most_ten(self):
        self.assertEqual(len(intake(QUESTION_IDS, ()).questions), 10)

    def test_asked_once_even_unanswered(self):
        r = intake(["input", "outcome"], (), ["input", "input"])
        self.assertEqual(r.questions, ("outcome",))
        self.assertEqual(r.unanswered, ("input", "outcome"))
        self.assertEqual(r.asked, ("input", "outcome"))

    def test_resumed_task_does_not_reset_cap(self):
        r = intake(QUESTION_IDS, (), QUESTION_IDS)
        self.assertEqual(r.questions, ())
        self.assertEqual(len(r.unanswered), 10)

    def test_unknown_question_id_is_rejected(self):
        with self.assertRaises(ValueError):
            intake(["arbitrary"], ())


class OutcomeTests(unittest.TestCase):
    def setUp(self):
        self.fields = dict(action="local_draft", owner_scope=True, target_current=True, capability=True)
        self.good = Receipt("fixture-operation", "fixture-target", "fixture-revision",
                            "fixture-result", "fixture-result", "independent_fixture", True)

    def run_decide(self, **mods):
        return decide(**{**self.fields, **mods})

    def test_routine_plan_is_not_an_execution(self):
        self.assertEqual(self.run_decide(), "eligible_synthetic_plan")

    def test_scope_and_target_must_both_match(self):
        for field in ("owner_scope", "target_current"):
            for value in (False, None, 1):
                with self.subTest(field=field, value=value):
                    self.assertEqual(self.run_decide(**{field: value}), "held_scope")

    def test_unavailable_is_handoff(self):
        self.assertEqual(self.run_decide(capability=False), "prepare_manual_handoff")

    def test_unknown_action_is_blocked(self):
        self.assertEqual(self.run_decide(action="machine_command"), "blocked_unknown_action")

    def test_consequential_actions_are_not_approved_by_this_reference(self):
        for action in ("external_send", "publish", "delete_original", "purchase", "account_change"):
            with self.subTest(action=action):
                self.assertEqual(self.run_decide(action=action), "specific_owner_review_required")

    def test_missing_receipt_only_allows_status_check(self):
        self.assertEqual(self.run_decide(prior="attempted"), "readback_only")

    def test_used_safe_status_check_holds(self):
        self.assertEqual(self.run_decide(prior="unknown", readback_used=True), "held_unknown_do_not_replay")

    def test_missing_readback_capability_holds(self):
        self.assertEqual(self.run_decide(prior="attempted", capability=False), "held_unknown_do_not_replay")

    def test_same_receipt_checks_exact_effect(self):
        self.assertEqual(self.run_decide(prior="attempted", receipt=self.good), "fixture_verified")

    def test_forged_or_stale_or_mismatched_receipts_hold(self):
        wrong = {
            "operation": "other", "target": "other", "revision": "older", "expected": "other",
            "value": "other", "source": "model", "fresh": False,
        }
        for field, val in wrong.items():
            with self.subTest(field=field):
                self.assertEqual(self.run_decide(prior="unknown", readback_used=True,
                                                receipt=replace(self.good, **{field: val})),
                                 "held_unknown_do_not_replay")

    def test_receipt_on_unattempted_step_does_not_verify(self):
        self.assertEqual(self.run_decide(receipt=self.good), "eligible_synthetic_plan")

    def test_cancelled_state_cannot_be_revived_by_receipt(self):
        self.assertEqual(self.run_decide(prior="canceled", receipt=self.good), "held_stopped")


class GuideTests(unittest.TestCase):
    def args(self, **changes):
        return {**dict(mode="agentic", owner_scope=True, window_current=True, stopped=False,
                       candidate="routine_navigation_proposal"), **changes}

    def test_agentic_only_suggests(self):
        self.assertEqual(guide_mode(**self.args()), "guide_suggestion_only")

    def test_assisted_shows_optional_prompt(self):
        self.assertEqual(guide_mode(**self.args(mode="assisted")), "show_optional_routine_prompt")

    def test_unknown_preference_is_assisted(self):
        self.assertEqual(guide_mode(**self.args(mode=None)), "show_optional_routine_prompt")

    def test_stop_cannot_be_toggled_away(self):
        for m in ("assisted", "agentic"):
            self.assertEqual(guide_mode(**self.args(mode=m, stopped=True)), "stop_no_suggestion")

    def test_scope_and_auth_are_mode_independent(self):
        self.assertEqual(guide_mode(**self.args(owner_scope=False)), "request_scope_or_hold")
        self.assertEqual(guide_mode(**self.args(window_current=False)), "request_scope_or_hold")

    def test_consequential_or_sensitive_still_requires_review(self):
        self.assertEqual(guide_mode(**self.args(candidate="publish")), "specific_owner_review_required")
        self.assertEqual(guide_mode(**self.args(sensitive=True)), "specific_owner_review_required")

    def test_unknown_or_arbitrary_input_is_blocked(self):
        self.assertEqual(guide_mode(**self.args(candidate="type_text")), "blocked_unknown_action")


if __name__ == "__main__":
    unittest.main()
