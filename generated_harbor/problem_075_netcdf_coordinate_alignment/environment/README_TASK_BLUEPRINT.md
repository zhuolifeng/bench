# Task Blueprint: NetCDF coordinate alignment

Source spec number: 075
Category: Scientific And Numerical Computing

## Failure Design

Climate aggregation averages mismatched lat/lon grids. Verifier checks coordinates and aggregate values.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
