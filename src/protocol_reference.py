"""Inert decision examples for Automate Anything. No tool or effect adapter."""
from dataclasses import dataclass

QUESTION_IDS = (
    "authority", "input", "destination", "consequences", "outcome",
    "constraints", "verification", "exceptions", "output", "fallback",
)
QUESTION_CAP = 10
ROUTINE = frozenset({"local_read", "local_draft", "fixture_test", "guide_suggestion"})
REVIEW = frozenset({"external_send", "publish", "delete_original", "purchase", "account_change"})

@dataclass(frozen=True)
class Intake:
    questions: tuple
    unanswered: tuple
    asked: tuple

def intake(required, known, asked=()):
    """Choose a single ordered batch of unique needed fields."""
    valid = set(QUESTION_IDS)
    r, k = set(required), set(known)
    prior = tuple(dict.fromkeys(asked))
    if not r <= valid or not k <= valid or not set(prior) <= valid or len(prior) > QUESTION_CAP:
        raise ValueError("unsupported or invalid question ID")
    outstanding = tuple(i for i in QUESTION_IDS if i in r and i not in k)
    available = QUESTION_CAP - len(prior)
    batch = tuple(i for i in outstanding if i not in prior)[:available]
    return Intake(batch, outstanding, prior + batch)

@dataclass(frozen=True)
class Receipt:
    operation: str
    target: str
    revision: str
    expected: str
    value: str
    source: str
    fresh: bool

def decide(*, action, owner_scope=False, target_current=False, capability=False,
           prior="new", readback_used=False, operation="fixture-operation",
           target="fixture-target", revision="fixture-revision",
           expectation="fixture-result", receipt=None):
    """Classify one synthetic state; never perform or approve an action."""
    if action not in ROUTINE and action not in REVIEW:
        return "blocked_unknown_action"
    if owner_scope is not True or target_current is not True:
        return "held_scope"
    if prior not in {"new", "attempted", "unknown", "verified", "canceled"}:
        return "held_unknown_state"
    if prior == "canceled":
        return "held_stopped"
    if prior in {"attempted", "unknown", "verified"}:
        if isinstance(receipt, Receipt) and (
            receipt.source == "independent_fixture" and receipt.fresh is True
            and (receipt.operation, receipt.target, receipt.revision)
                == (operation, target, revision)
            and receipt.expected == expectation and receipt.value == expectation
        ):
            return "fixture_verified"
        if readback_used is False and capability is True:
            return "readback_only"
        return "held_unknown_do_not_replay"
    if action in REVIEW:
        return "specific_owner_review_required"
    if capability is not True:
        return "prepare_manual_handoff"
    return "eligible_synthetic_plan"

def guide_mode(*, mode, owner_scope, window_current, stopped,
               candidate, sensitive=False):
    """Classify optional presentation prompts. No permission is persisted."""
    if stopped is not False:
        return "stop_no_suggestion"
    if owner_scope is not True or window_current is not True:
        return "request_scope_or_hold"
    if sensitive is not False or candidate in REVIEW:
        return "specific_owner_review_required"
    if candidate not in {"observe", "guide_suggestion", "routine_navigation_proposal"}:
        return "blocked_unknown_action"
    if mode not in {"assisted", "agentic"}:
        mode = "assisted"
    if candidate == "routine_navigation_proposal" and mode == "assisted":
        return "show_optional_routine_prompt"
    return "guide_suggestion_only"
