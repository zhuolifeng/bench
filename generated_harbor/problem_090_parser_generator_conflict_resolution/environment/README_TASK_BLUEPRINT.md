# Task Blueprint: Parser generator conflict resolution

Source spec number: 090
Category: Algorithmic And Formal Tasks

## Failure Design

Grammar accepts invalid nested expressions due to precedence rule. Verifier runs positive and negative fixtures.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
