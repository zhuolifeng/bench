# Task Blueprint: Constraint programming timeout

Source spec number: 088
Category: Algorithmic And Formal Tasks

## Failure Design

Model uses weak constraints and times out on medium instances. Improve formulation. Verifier checks optimal result under time limit.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
