# Task Blueprint: TLA+ invariant strengthening

Source spec number: 083
Category: Algorithmic And Formal Tasks

## Failure Design

Model passes safety but liveness counterexample remains. Fix spec and invariant. Verifier runs TLC with config.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
