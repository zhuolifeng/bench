# Task Blueprint: Log sampling correctness

Source spec number: 100
Category: Observability And Reliability

## Failure Design

Error logs are sampled like info logs, hiding rare failures. Verifier generates mixed logs and checks sampling policy.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
