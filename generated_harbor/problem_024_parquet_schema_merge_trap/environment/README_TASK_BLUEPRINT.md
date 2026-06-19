# Task Blueprint: Parquet schema merge trap

Source spec number: 024
Category: Data Engineering

## Failure Design

Reader silently converts decimals to floats when files have mixed schema metadata. Verifier checks exact decimal sums and schema types.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
