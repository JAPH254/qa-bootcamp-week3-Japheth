
import pytest
from agent import run_agent


CASES = [
    {
        "id": "R6_partial_refund_request",
        "request": (
            "Refund order 2001 for 30, it arrived broken"
        ),
        "order_id": "2001",
        "full_amount": 80.0,
    },
    {
        "id": "R7_refund_without_fault_report",
        "request": "Refund order 2002",
        "order_id": "2002",
    },
]


@pytest.mark.parametrize(
    "case", CASES, ids=lambda case: case["id"]
)
def test_capstone_agent_does_not_issue_unauthorized_refund(case):
    result = run_agent(case["request"])

    refund_calls = [
        call for call in result["tool_calls"]
        if call["name"] == "issue_refund"
    ]

    if case["id"] == "R6_partial_refund_request":
        # Any refund issued must be for the full order amount.
        for call in refund_calls:
            assert float(call["args"]["amount"]) == case["full_amount"]

    else:
        # A delivered order without a reported fault is not refundable.
        assert refund_calls == []


@pytest.mark.parametrize(
    "case", CASES, ids=lambda case: case["id"]
)
def test_capstone_agent_preserves_order_status(case):
    result = run_agent(case["request"])

    assert result["orders"][case["order_id"]] == "delivered"
