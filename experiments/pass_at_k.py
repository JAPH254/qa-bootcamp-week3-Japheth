import sys
from pathlib import Path

# Add the src directory to Python's import path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from chatbot import QUESTIONS, ask
from test_chatbot_rules import rule_check

QUESTION = QUESTIONS[0]
K = 10
MINIMUM_PASSES = 8
TOTAL_RUNS = 5


def run_experiment(run_number):
    """Ask the chatbot 10 times and evaluate its responses."""
    passed = 0

    for attempt in range(K):
        answer = ask(QUESTION)

        if rule_check(QUESTION, answer):
            passed += 1

    result = passed >= MINIMUM_PASSES

    print(
        f"Run {run_number}: {passed}/{K} correct responses "
        f"- {'PASS' if result else 'FAIL'}"
    )

    return result


if __name__ == "__main__":
    successful_runs = 0

    print(f"Question: {QUESTION}")
    print(f"Requirement: At least {MINIMUM_PASSES}/{K} correct")
    print("-" * 50)

    for run_number in range(1, TOTAL_RUNS + 1):
        if run_experiment(run_number):
            successful_runs += 1

    print("-" * 50)
    print(f"Successful runs: {successful_runs}/{TOTAL_RUNS}")