# Task Blueprint: DuckDB nested JSON flattening

Source spec number: 026
Category: Data Engineering

## Failure Design

A transformation duplicates rows when optional arrays are empty. Fix flatten logic. Verifier compares result table to golden CSV.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
