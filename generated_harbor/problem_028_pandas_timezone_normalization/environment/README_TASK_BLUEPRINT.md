# Task Blueprint: Pandas timezone normalization

Source spec number: 028
Category: Data Engineering

## Failure Design

Daily metrics are off around DST due to naive timestamps. Verifier checks boundary days in multiple time zones.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
