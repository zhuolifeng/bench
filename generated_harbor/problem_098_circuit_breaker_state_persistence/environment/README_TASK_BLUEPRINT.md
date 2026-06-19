# Task Blueprint: Circuit breaker state persistence

Source spec number: 098
Category: Observability And Reliability

## Failure Design

Breaker remains open after process restart because state file is stale. Verifier simulates restart and recovery.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
