# Task Blueprint: Incremental topological sort

Source spec number: 087
Category: Algorithmic And Formal Tasks

## Failure Design

Scheduler fails when edge deletion removes a cycle. Verifier mutates graph and checks order validity.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
