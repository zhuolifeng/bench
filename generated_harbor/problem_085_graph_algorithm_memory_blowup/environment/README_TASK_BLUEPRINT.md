# Task Blueprint: Graph algorithm memory blowup

Source spec number: 085
Category: Algorithmic And Formal Tasks

## Failure Design

Shortest-path implementation stores all paths instead of parents. Verifier runs large graph within memory limit.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
