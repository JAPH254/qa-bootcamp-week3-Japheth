# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
## Day 13 – API Fixtures and Database Data-Quality Testing

### 1. Cart API Testing

**Files:**
- `tests/conftest.py`
- `tests/test_cart.py`

The cart fixture is responsible for creating a cart before a test and deleting it after the test finishes.

The planned cart API tests cover:

1. Adding a product to a cart and verifying that it appears in the cart.
2. Submitting a cart request without a quantity and verifying that the API returns HTTP 422 with an appropriate validation message.

**Fixture cleanup verification:**

An intentional test failure is introduced to verify that fixture teardown still executes. The cart ID is printed during the test, and a subsequent GET request is used to confirm that the deleted cart returns HTTP 404.

**Evidence required:**
- Passing cart test run.
- Intentional failure showing the cart ID.
- HTTP 404 response confirming cleanup.
- Restored passing test run.

*Status: In progress — complete this section after implementing and verifying the cart fixture and tests.*

### 2. SQLite Database Fixture

**File:** `tests/conftest.py`

Implemented a pytest fixture named `db` to access the SQLite database at `data/shop.db`.

The fixture:
- Opens the database in read-only mode.
- Provides a connection to test functions using `yield`.
- Closes the database connection after each test.

A database connection test was implemented in `tests/test_db_fixture.py` and passed successfully.

### 3. Database Data-Quality Tests

**File:** `tests/test_shop_data.py`

Five database integrity rules were converted into automated pytest tests using the SQL queries from `sql/data-quality.sql`.

**Test results:**

| Data-quality rule | Violations | Result |
|---|---:|---|
| Every order belongs to an existing customer | 3 | Failed |
| Customer emails must be unique | 2 duplicate groups | Failed |
| Order item quantity must be at least 1 | 4 | Failed |
| Products must not have negative stock | 0 | Passed |
| Every order must have at least one item | 2 | Failed |

### 4. Failure Classification and Evidence

**1. Orders referencing non-existent customers**

Three orphan orders were found: order IDs 1, 24 and 48. Their customer IDs are 9003, 9002 and 9001 respectively.

Classification: Product/data defect.

**2. Duplicate customer emails**

Two duplicate email groups were found:
- `faraji.bello@example.com` – 2 records.
- `neema.achola@example.com` – 2 records.

Classification: Product/data defect.

**3. Invalid order item quantities**

Four order items were found with quantities of 0, -2, -1 and 0.

Classification: Product/data defect.

**4. Negative product stock**

No products with negative stock were found.

Classification: No defect detected.

**5. Orders without order items**

Two orders, IDs 11 and 36, were found without associated order items.

Classification: Product/data defect.

### 5. Database Test Execution

Command:

```bash
pytest tests/test_shop_data.py -v
```

Latest result:

```text
5 tests collected
4 failed, 1 passed
```

The four failures are intentional findings caused by existing data-quality issues. The tests are functioning as expected, and the database was accessed in read-only mode.

### 6. How to Run the Tests

Activate the virtual environment:

```bash
source venv/Scripts/activate
```

Run the complete test suite:

```bash
pytest -v
```

Run the database tests:

```bash
pytest tests/test_shop_data.py -v
```

Run the cart tests:

```bash
pytest tests/test_cart.py -v
```

### 7. Conclusion

This work demonstrates the use of pytest fixtures for resource management, API validation using Requests, and automated SQLite data-quality checks.

The database tests identified four categories of existing data-quality problems, while the stock validation passed without detecting any violations.