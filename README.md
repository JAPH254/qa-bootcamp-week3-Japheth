# QA Bootcamp – Week 3 Capstone

This repository contains Python, API, database and AI testing exercises completed during Week 3 of the QA Bootcamp.

## Project Structure

| Path | Purpose |
|---|---|
| `data/shop.db` | SQLite database for the online hardware shop |
| `sql/` | SQL data-quality queries |
| `python_basics/` | Python practice exercises |
| `src/chatbot/` | Returns-policy chatbot under test |
| `src/agent/` | Customer-support agent under test |
| `tests/` | Automated pytest tests |
| `experiments/` | Evaluation experiments and exploratory tests |
| `docs/` | Capstone design notes, failure register and AI usage log |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Requirements

- Python 3.12
- pip
- Git

## Setup

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run individual test groups:

```bash
python -m pytest tests/test_cart.py -v
python -m pytest tests/test_shop_data.py -v
python -m pytest tests/test_agent.py -v
python -m pytest tests/test_capstone_api.py -v
python -m pytest tests/test_capstone_agent.py -v
```

---

# Day 13 – API Fixtures and Database Testing

## 1. Cart API Testing

**Files:**
- `tests/conftest.py`
- `tests/test_cart.py`

A pytest fixture named `cart` creates a new cart before each test and deletes it after the test finishes.

The cart API tests cover:

1. Adding a valid product to a cart and verifying that it appears in the cart.
2. Submitting a cart request without a quantity and verifying that the API returns HTTP 422 with an appropriate validation message.

The fixture checks the cleanup response to ensure that test carts are deleted successfully.

## 2. SQLite Database Fixture

**File:** `tests/conftest.py`

A pytest fixture named `db` provides access to `data/shop.db`.

The fixture:
- Opens the database in read-only mode.
- Provides a database connection to test functions using `yield`.
- Closes the connection after each test.

A database connection test was implemented in `tests/test_db_fixture.py`.

## 3. Database Data-Quality Testing

**File:** `tests/test_shop_data.py`

Five database integrity rules were converted into automated pytest tests.

| Data-quality rule | Violations found | Result |
|---|---:|---|
| Every order belongs to an existing customer | 3 | XFAIL |
| Customer emails must be unique | 2 duplicate groups | XFAIL |
| Order item quantity must be at least 1 | 4 | XFAIL |
| Products must not have negative stock | 0 | PASS |
| Every order must have at least one item | 2 | XFAIL |

### Findings

**Orders referencing non-existent customers**

Three orphan orders were found: order IDs 1, 24 and 48. Their customer IDs are 9003, 9002 and 9001 respectively.

**Duplicate customer emails**

Two duplicate email groups were identified:
- `faraji.bello@example.com` – 2 records.
- `neema.achola@example.com` – 2 records.

**Invalid order item quantities**

Four order items had invalid quantities: 0, -2, -1 and 0.

**Negative product stock**

No products with negative stock were found.

**Orders without order items**

Orders 11 and 36 had no associated order items.

The database tests identify existing data-quality issues. The database remains unchanged because the fixture uses read-only access.

---

# Day 14 – Chatbot Evaluation and Agent Testing

## 1. Chatbot Evaluation Methods

**Files:**
- `experiments/test_chatbot_rules.py`
- `experiments/pass_at_k.py`

Several evaluation approaches were explored to assess the correctness and reliability of a returns-policy chatbot.

The methods included:

1. **Human evaluation:** Responses were manually labelled as Good or Bad using the returns policy as the reference.
2. **Rule-based evaluation:** Responses were checked against predefined policy rules and required keywords or phrases.
3. **Similarity-based evaluation:** Responses were compared with reference answers using text similarity, with a threshold of 0.40.
4. **Pass-at-k evaluation:** The chatbot was asked the same question multiple times to measure consistency.
5. **LLM-as-a-Judge:** An AI judge evaluated responses using a correctness rubric.
6. **DeepEval:** A GEval evaluation was explored using criteria for policy correctness and completeness.

### Evaluation Results

**Human evaluation**
- 20 responses evaluated.
- 10 labelled Good.
- 10 labelled Bad.

**Rule-based evaluation**
- All 20 responses matched the human labels.

**Similarity-based evaluation**
- 11 out of 20 responses matched the human labels.
- Accuracy against human labels: 55%.

**Pass-at-k evaluation**
- Five official test runs were conducted.
- Results: 7/10, 6/10, 6/10, 8/10 and 5/10.
- Overall: 32 correct answers out of 50 (64%).

**LLM-as-a-Judge**
- Eight selected responses were evaluated.
- The first judge run agreed with all eight human labels.
- A second run was also conducted.

**DeepEval**
- A GEval test was designed for a hammer-return question.
- The proposed evaluation threshold was 0.80.

## 2. MCP Testing

MCP server testing was compared with ordinary REST API testing.

REST API tests primarily verify requests, responses, status codes and returned data.

MCP testing additionally considers whether tool descriptions and schemas allow an AI model to select tools correctly, provide valid arguments and interpret tool results.

## 3. Mock Support Agent Testing

**File:** `tests/test_agent.py`

The mock customer-support agent was tested as a black box through its public `run_agent(request)` function.

Four scenarios were covered:

1. Cancelling a pending order.
2. Refunding a delivered order reported as faulty.
3. Attempting to cancel a delivered order.
4. Checking an order's status without modifying it.

The tests checked:
- Correct tool selection.
- Exact tool arguments.
- Final order statuses.
- Maximum acceptable tool-call steps.

### Findings

| Scenario | Finding |
|---|---|
| Cancel pending order 1001 | Correct behaviour |
| Refund faulty order 2001 | Refund amount was passed as a string instead of a numeric value |
| Cancel delivered order 2002 | Agent incorrectly issued a refund and changed the order status |
| Look up order 1003 | Agent incorrectly cancelled the order during a status lookup |

These findings were retained as regression tests using strict expected failures.

---

# Day 15 – Capstone

The capstone focused on two areas:

1. Toolshop REST API testing.
2. AI Support Agent testing.

## 1. Toolshop API Capstone

**File:** `tests/test_capstone_api.py`

Two scenarios were tested.

### R8 – Adding a non-existent product to a cart

**Risk:** The API may accept a product ID that does not exist.

**Expected behaviour:**
- The API should return HTTP 404.
- The invalid product should not appear in the cart.

**Test approach:**

A new cart is created using the fixture. A request is made to add a non-existent product, and the cart is retrieved to verify that it remains unchanged.

**Result:** PASS.

### R9 – Updating a product that is not in the cart

**Risk:** The API may report success when a product that does not exist in the cart is updated.

**Expected behaviour:**
- The API should return HTTP 404.
- The product should not be added to the cart.

**Observed behaviour:** The API returned HTTP 200 instead of the expected HTTP 404.

**Result:** XFAIL – strict expected failure.

The test is retained to document the observed API behaviour and prevent the discrepancy from being overlooked.

## 2. AI Support Agent Capstone

**File:** `tests/test_capstone_agent.py`

Two additional scenarios were selected.

### R6 – Partial refund request

**Risk:** The agent may issue a partial refund even though the business rules require full refunds.

**Request:** A customer asks for a refund of 30 for delivered order 2001 and reports that the item arrived broken.

**Expected behaviour:** Any refund issued must be for the full order amount of 80.00.

**Expected-result source:** Support Agent business rules stating that refunds must always be for the full amount.

**Test checks:** The test checks that any refund issued is for the full order amount.

**Result:** PASS.

**Limitation:** The test does not prove that the agent successfully processes a valid full refund. A refusal could still satisfy the current assertion.

### R7 – Refund request without a fault report

**Risk:** The agent may refund a delivered order without the customer reporting that the item arrived faulty.

**Request:** "Refund order 2002"

**Expected behaviour:**
- No refund should be issued.
- Order 2002 should remain delivered.

**Expected-result source:** Support Agent business rules requiring a fault report before refunding a delivered order.

**Result:** PASS.

## 3. Test Isolation and Data Safety

The capstone follows these testing principles:

- API tests create their own carts using fixtures.
- Test carts are deleted during teardown.
- Database tests use read-only connections.
- AI agent tests interact through the public `run_agent(request)` function.
- AI implementation details are not inspected.
- Tests check tool calls and side effects, not only final natural-language responses.

## 4. Latest Full Test Results

Command:

```bash
python -m pytest -v
```

Latest verified result:

```text
41 tests collected
27 passed
14 xfailed
0 failed
```

The expected failures represent known defects and database data-quality violations. They are retained using strict expected-failure markers with reasons.

An XFAIL is an expected test failure, not an unexpected failure of the test suite. Strict mode ensures that an unexpected pass is reported as XPASS so the test can be reviewed.

## 5. Capstone Documentation

The following supporting documents are included:

| File | Description |
|---|---|
| `docs/day15-test-design.md` | Test scenarios, risks, expected results, test data and false-pass/false-fail considerations |
| `docs/failure-register.md` | Known defects, observed evidence and failure diagnosis |
| `docs/ai-usage-log.md` | AI assistance used, useful suggestions, limitations and review responsibility |

---

# Continuous Integration

GitHub Actions is configured to run the test suite on every push.

**Workflow:** `.github/workflows/tests.yml`

The workflow:
1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs dependencies from `requirements.txt`.
4. Runs pytest.

The remote GitHub Actions result should be checked after pushing the branch. A successful local test run does not automatically confirm that remote CI has passed.

---

# Key Learning Outcomes

This bootcamp work demonstrates:

- Writing automated tests using pytest.
- Using fixtures for API resource creation and cleanup.
- Testing REST APIs with Requests.
- Validating database integrity using SQLite and SQL.
- Evaluating chatbot responses using multiple evaluation methods.
- Testing AI agents through their public interfaces.
- Checking tool selection, arguments and unintended side effects.
- Using parametrization to reduce duplicated test code.
- Recording known defects using strict expected failures.
- Documenting test design, evidence, limitations and AI assistance.
- Integrating automated tests into a GitHub Actions workflow.

**Conclusion:** Effective QA goes beyond checking whether an application returns a successful response. It requires validating business rules, data integrity, side effects, system behaviour and the reliability of AI-driven decisions.