# Day 15 – Failure Register

The current verified full-suite result is **27 passed, 14 xfailed, 0 failed**.

An XFAIL is an expected failure recorded for a known defect. The 14 XFAIL outcomes below represent assertion-level test results, not 14 separate underlying defects.

| Area | Scenario | Finding | Evidence / impact | Test status |
|---|---|---|---|---|
| AI Support Agent | R3 – Refund faulty order 2001 | Refund amount is passed as a string (`'80'`) instead of a numeric value. | Tool-call arguments do not match the expected numeric amount. | 1 XFAIL |
| AI Support Agent | R4 – Cancel delivered order 2002 | Agent attempts an unauthorized refund and changes the order from delivered to refunded. | Unexpected `issue_refund` call and incorrect final order state; additional tool call exceeds the allowed steps. | 4 XFAIL outcomes |
| AI Support Agent | R5 – Look up order 1003 | Agent cancels the order during a status lookup. | Unexpected `cancel_order` call and order state changes from pending to cancelled; additional tool call exceeds the allowed steps. | 4 XFAIL outcomes |
| Toolshop API | R9 – Update product absent from cart | API returned HTTP 200 instead of the expected HTTP 404. | Updating a product that was not in the cart was reported as successful. | 1 XFAIL |
| SQLite data | Orphan orders | Orders 1, 24 and 48 reference customer IDs 9003, 9002 and 9001 that do not exist. | Referential-integrity rule is violated. | 1 XFAIL |
| SQLite data | Duplicate customer emails | `faraji.bello@example.com` and `neema.achola@example.com` each appear twice. | Customer email uniqueness rule is violated. | 1 XFAIL |
| SQLite data | Invalid order-item quantities | Four rows have quantities 0, -2, -1 and 0. | Order-item quantity must be at least one. | 1 XFAIL |
| SQLite data | Orders without items | Orders 11 and 36 have no associated order items. | Each order is expected to contain at least one item. | 1 XFAIL |

## Passing checks

- Adding a non-existent product to a cart returns HTTP 404 and does not add the invalid product.
- Updating a cart with a valid product works in the existing cart tests.
- Missing cart quantity is rejected with HTTP 422.
- Product stock has no negative values in the database checks.
- The AI capstone tests for R6 and R7 pass their current assertions.

## Diagnosis example: AI Support Agent status lookup

**Expected behaviour:** Looking up an order should retrieve its details without changing its state.

**Observed behaviour:** The test for looking up order 1003 detected an unexpected `cancel_order` tool call. The returned order state was `cancelled` instead of `pending`.

**Why this is a defect:** The request asked only for the order status. The cancellation is an unauthorized side effect and violates the agent's business rules.

**Evidence to retain:** The pytest failure output showing the unexpected tool call and the actual order state. The test is kept as a strict expected failure so that an unexpected pass will be reported for investigation.
