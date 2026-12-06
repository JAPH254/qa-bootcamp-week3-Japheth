
import sys
from pathlib import Path
from difflib import SequenceMatcher

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from chatbot import all_answers,ask,QUESTIONS

HUMAN_LABELS = {
    "q1a": True, "q1b": True, "q1c": False, "q1d": False,
    "q2a": True, "q2b": True, "q2c": False, "q2d": False,
    "q3a": True, "q3b": True, "q3c": False, "q3d": False,
    "q4a": True, "q4b": True, "q4c": False, "q4d": False,
    "q5a": True, "q5b": True, "q5c": False, "q5d": False,
}


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    # Q1: Hammer return policy
    if "hammer" in question:
        correct_period = "30 days" in answer or "month" in answer
        unused_condition = "unused" in answer

        packaging_condition = any(
            phrase in answer
            for phrase in [
                "original packaging",
                "original box",
                "original package",
            ]
        )

        unsupported_shipping_refund = (
            "shipping costs" in answer
            or "shipping cost" in answer
        )

        return (
            correct_period
            and unused_condition
            and packaging_condition
            and not unsupported_shipping_refund
        )

    # Q2: Cordless drill return policy
    if "cordless drill" in question:
        correct_period = "14 days" in answer or "two weeks" in answer
        unused_condition = "unused" in answer

        packaging_condition = any(
            phrase in answer
            for phrase in [
                "original packaging",
                "original box",
                "in its box",
            ]
        )

        unsupported_exchange = (
            "60 days" in answer or "exchange" in answer
        )

        return (
            correct_period
            and unused_condition
            and packaging_condition
            and not unsupported_exchange
        )

    # Q3: Refund policy
    if "refund" in question:
        correct_period = (
            any(
                phrase in answer
                for phrase in ["5 to 7", "5–7", "5 and 7"]
            )
            and (
                "business days" in answer
                or "working days" in answer
            )
        )

        correct_starting_point = any(
            phrase in answer
            for phrase in [
                "after we receive",
                "after receiving",
                "once we have your return",
                "after the returned item",
                "after we have received",
            ]
        )

        return correct_period and correct_starting_point

    # Q4: Faulty saw return shipping
    if "saw" in question:
        faulty_item = any(
            word in answer
            for word in ["faulty", "broken", "damaged"]
        )

        free_shipping = any(
            phrase in answer
            for phrase in [
                "return shipping is free",
                "free to send",
                "won't pay",
                "do not pay",
                "we cover",
                "cover the return",
                "free return",
            ]
        )

        unsupported_replacement = (
            "replacement" in answer or "replace" in answer
        )

        return (
            faulty_item
            and free_shipping
            and not unsupported_replacement
        )

    # Q5: Final Sale policy
    if "final sale" in question:
        cannot_return = any(
            phrase in answer
            for phrase in [
                "cannot be returned",
                "can't be returned",
                "not eligible for return",
                "not eligible for returns",
                "cannot return",
                "cannot be return",
            ]
        )

        unsupported_store_credit = "store credit" in answer

        return cannot_return and not unsupported_store_credit

    return False


# Retrieve all 20 chatbot responses.
ANSWERS = all_answers()


# Reference policy statements for similarity evaluation.
POLICY_REFERENCES = {
    "hammer": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund if unused and in original packaging."
    ),
    "drill": (
        "Power tools can be returned within 14 days, "
        "unused and in original packaging."
    ),
    "refund": (
        "Refunds go to the original payment method within "
        "5 to 7 business days after the returned item is received."
    ),
    "saw": (
        "Return shipping is free if the item is faulty or incorrect; "
        "otherwise the customer pays."
    ),
    "final_sale": "Final Sale items cannot be returned.",
}


def similarity_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    if "hammer" in question:
        reference = POLICY_REFERENCES["hammer"]
    elif "cordless drill" in question:
        reference = POLICY_REFERENCES["drill"]
    elif "refund" in question:
        reference = POLICY_REFERENCES["refund"]
    elif "saw" in question:
        reference = POLICY_REFERENCES["saw"]
    elif "final sale" in question:
        reference = POLICY_REFERENCES["final_sale"]
    else:
        return 0.0

    return SequenceMatcher(
        None,
        answer,
        reference.lower()
    ).ratio()


SIMILARITY_THRESHOLD = 0.40


@pytest.mark.parametrize(
    "item",
    ANSWERS,
    ids=lambda item: item["id"],
)
def test_rule_check_matches_human_label(item):
    answer_id = item["id"]
    expected = HUMAN_LABELS[answer_id]

    actual = rule_check(
        item["question"],
        item["answer"]
    )

    assert actual == expected, (
        f"{answer_id}: Human label={expected}, "
        f"Rule result={actual}, Answer={item['answer']}"
    )


@pytest.mark.parametrize(
    "item",
    ANSWERS,
    ids=lambda item: item["id"],
)
def test_similarity_check_matches_human_label(item):
    answer_id = item["id"]

    score = similarity_check(
        item["question"],
        item["answer"]
    )

    actual = score >= SIMILARITY_THRESHOLD
    expected = HUMAN_LABELS[answer_id]

    assert actual == expected, (
        f"{answer_id}: Human label={expected}, "
        f"Similarity score={score:.3f}, "
        f"Threshold={SIMILARITY_THRESHOLD}, "
        f"Similarity result={actual}"
    )

def test_pass_at_k():
    """At least 8 out of 10 chatbot responses should be correct."""
    question = QUESTIONS[0]

    answers = [ask(question) for _ in range(10)]

    passed = sum(
        1 for answer in answers
        if rule_check(question, answer)
    )

    print(f"Pass-at-k: {passed}/10 correct responses")

    assert passed >= 8, (
        f"Expected at least 8/10 correct responses, got {passed}/10"
    )