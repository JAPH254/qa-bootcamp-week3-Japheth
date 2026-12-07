# Day 15 – AI Usage Log

## How AI was used

AI assistance was used to:
- Explain pytest concepts and help interpret test output.
- Suggest additional risks to consider for the Support Agent.
- Help draft test code and documentation.
- Review test assertions and identify possible false-pass and false-fail risks.
- Help organize the failure register and README.

## Test scenarios and human decisions

The selected capstone areas were the Toolshop API and AI Support Agent.

The additional Support Agent scenarios were R6 (partial refund request) and R7 (refund request without a fault report). The business rules were used as the basis for deciding the expected behaviour. The tests were run against the agent and their assertions were reviewed against the observed results.

## One useful idea AI raised

AI highlighted that agent tests should inspect tool calls and resulting order states, not only the final natural-language answer. This is important because an agent could give a reassuring response while still making an unauthorized change.

## One limitation or mistake identified

The initial R6 test design risked assuming that the agent would successfully issue a full refund for every partial-refund request. Running the test showed that the agent could refuse the request. The assertion was therefore narrowed to ensure that any refund issued is for the full amount.

This means R6 does not prove that the agent can successfully process a valid full refund. A blanket refusal could still pass this particular assertion, and that limitation is documented in the design notes.

## Review and responsibility

AI-generated suggestions and code were reviewed and tested. The expected outcomes must remain grounded in the project API documentation and business rules. The person submitting this work is responsible for understanding the test purpose, assertions, fixtures, observed failures and limitations.
