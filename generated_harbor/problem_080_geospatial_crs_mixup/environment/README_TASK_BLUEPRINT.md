# Task Blueprint: Geospatial CRS mixup

Source spec number: 080
Category: Scientific And Numerical Computing

## Failure Design

Buffer distances computed in degrees instead of meters. Verifier checks projected area against expected bounds.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
