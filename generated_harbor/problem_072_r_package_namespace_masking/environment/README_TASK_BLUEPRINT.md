# Task Blueprint: R package namespace masking

Source spec number: 072
Category: Scientific And Numerical Computing

## Failure Design

Analysis script calls wrong `filter` after dependency update. Fix explicit namespace usage. Verifier checks output CSV and session info.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
