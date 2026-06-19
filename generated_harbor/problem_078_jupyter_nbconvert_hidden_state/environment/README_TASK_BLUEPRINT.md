# Task Blueprint: Jupyter nbconvert hidden state

Source spec number: 078
Category: Scientific And Numerical Computing

## Failure Design

Notebook passes interactively but fails from clean execution. Fix cell ordering and imports. Verifier runs `nbconvert --execute`.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
