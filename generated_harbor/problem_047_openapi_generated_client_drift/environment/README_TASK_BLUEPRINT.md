# Task Blueprint: OpenAPI generated client drift

Source spec number: 047
Category: Web And API Engineering

## Failure Design

API changed nullable field semantics and generated client crashes. Fix schema or client wrapper. Verifier regenerates client and runs contract tests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
