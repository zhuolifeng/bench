# Task Blueprint: Nginx upstream retry storm

Source spec number: 014
Category: Distributed Services And DevOps

## Failure Design

Misconfigured retry policy hides 500s and overloads a failing backend. Fix route policy and health checks. Verifier inspects access logs and response codes.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
