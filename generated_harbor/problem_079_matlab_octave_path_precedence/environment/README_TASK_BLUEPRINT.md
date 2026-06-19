# Task Blueprint: MATLAB/Octave path precedence

Source spec number: 079
Category: Scientific And Numerical Computing

## Failure Design

Script loads stale helper from parent directory. Fix path setup. Verifier runs in clean and nested working dirs.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
