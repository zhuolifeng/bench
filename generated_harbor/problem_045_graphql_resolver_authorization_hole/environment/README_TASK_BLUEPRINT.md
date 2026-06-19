# Task Blueprint: GraphQL resolver authorization hole

Source spec number: 045
Category: Web And API Engineering

## Failure Design

Nested resolver bypasses tenant filter. Fix context propagation. Verifier sends cross-tenant queries and expects denial.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
