# Task Blueprint: Retry budget enforcement

Source spec number: 097
Category: Observability And Reliability

## Failure Design

Client retries indefinitely on 429 despite budget settings. Verifier mocks server and counts attempts.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
