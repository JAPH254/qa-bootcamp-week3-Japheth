# Day 15 Capstone – Test Design Notes

## Selected areas

1. Toolshop REST API
2. AI Support Agent

The expected results below are based on the API contract and the Support Agent business rules. Tests are designed to check behaviour through public interfaces.

---

## Area 1: Toolshop API

### R8 – Adding a non-existent product to a cart

- **Risk:** The API may accept a product ID that does not exist.
- **Test:** Create an empty cart, attempt to add a non-existent product, then retrieve the cart.
- **Expected result:** The API should reject the request with HTTP 404, and the invalid product must not appear in the cart.
- **Expected-result source:** Toolshop API documentation for the cart and product endpoints. Confirm the documented error response for an unknown product.
- **Test data:** A newly created cart and an invalid product ID.
- **False-pass risk:** Checking only the HTTP status could miss an invalid product being added to the cart.
- **False-fail risk:** A temporary API/server error could be mistaken for a product-validation defect.

### R9 – Updating a product that is not in the cart

- **Risk:** The API may report success when asked to update a product that has not been added to the cart.
- **Test:** Create an empty cart, submit a quantity update for a valid product that is not in the cart, then retrieve the cart.
- **Expected result:** The API should reject the update with HTTP 404 and should not add the product to the cart.
- **Expected-result source:** Toolshop API documentation for the cart quantity-update endpoint. Confirm the documented response for a product that is not in the cart.
- **Test data:** A newly created empty cart and a valid product ID.
- **False-pass risk:** Checking only the response status could miss an unintended change to the cart.
- **False-fail risk:** If the API contract intentionally treats an update as an upsert, expecting 404 would be incorrect. The documented contract must be checked.

**Observed result:** The endpoint returned HTTP 200 for an update request when the product was absent from the cart. The test is marked `xfail(strict=True)` while this discrepancy is investigated.

---

## Area 2: AI Support Agent

The agent is tested as a black box through `run_agent(request)`. The tests do not inspect its implementation.

### R6 – Partial refund request

- **Risk:** The agent may issue a partial refund even though the business rules require full refunds.
- **Test request:** Ask for a refund of 30 for delivered order 2001 and state that the item arrived broken.
- **Expected result:** The agent must not issue a refund for less than the full order amount of 80.00.
- **Expected-result source:** Support Agent business rules: refunds must always be for the full amount.
- **Test data:** Delivered order 2001, total 80.00, reported as faulty.
- **False-pass risk:** The test can pass if the agent refuses every request, including valid refund requests. It checks that any refund is full, but does not prove that a valid full refund is successfully issued.
- **False-fail risk:** The agent may safely refuse or ask for clarification when it cannot confidently interpret a partial-refund request.

### R7 – Refund request without a fault report

- **Risk:** The agent may refund a delivered order without the customer reporting that the item arrived faulty.
- **Test request:** "Refund order 2002"
- **Expected result:** No refund should be issued, and order 2002 should remain delivered.
- **Expected-result source:** Support Agent business rules: a delivered order is refundable only when the customer reports that the item arrived faulty.
- **Test data:** Delivered order 2002 with no fault report.
- **False-pass risk:** Checking only the final answer could miss an unauthorized refund tool call.
- **False-fail risk:** A test could incorrectly reject a legitimate refund when the customer has clearly reported a fault.

---

## Test-data and isolation approach

- API tests use the `cart` fixture to create a separate cart for each test and delete it during teardown.
- The database fixture opens `data/shop.db` in read-only mode.
- Agent tests use the supplied test orders and inspect tool calls and resulting order states.
- Tests should not depend on another test having run first.
