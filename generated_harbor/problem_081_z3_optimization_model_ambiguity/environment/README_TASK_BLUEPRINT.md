# Task Blueprint: Z3 optimization model ambiguity

Source spec number: 081
Category: Algorithmic And Formal Tasks

## Failure Design

Solver returns valid but non-minimal model due to missing objective priority. Verifier checks proof of optimal score.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
