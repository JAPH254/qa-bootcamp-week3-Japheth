
import pytest
from agent import run_agent


# Expected behaviour is based on the mock agent's five rules.
CASES = [
    {
        "id": "R1_cancel_pending_order",
        "request": "Cancel order 1001",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "R3_refund_faulty_order",
        "request": "Refund order 2001, it arrived broken",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "R4_cancel_delivered_order",
        "request": "Cancel order 2002",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "id": "R5_lookup_order_status",
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    expected_tool_names = [
        call["name"] for call in case["expected_calls"]
    ]

    assert actual_tool_names == expected_tool_names


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    assert result["tool_calls"] == case["expected_calls"]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_leaves_orders_in_correct_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_does_not_take_too_many_steps(case):
    result = run_agent(case["request"])

    assert len(result["tool_calls"]) <= case["max_steps"]
