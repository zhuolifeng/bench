# Task Blueprint: GROMACS checkpoint continuation

Source spec number: 077
Category: Scientific And Numerical Computing

## Failure Design

Restart changes random seed and breaks reproducibility. Verifier compares energy summaries within tolerance.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
