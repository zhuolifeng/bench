# Task Blueprint: Dynamic programming off-by-one

Source spec number: 086
Category: Algorithmic And Formal Tasks

## Failure Design

Matrix-chain solver returns correct cost but invalid parenthesization. Verifier checks both cost and reconstruction.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
