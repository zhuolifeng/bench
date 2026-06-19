# Task Blueprint: MLflow artifact path portability

Source spec number: 037
Category: Machine Learning And MLOps

## Failure Design

Model registry stores absolute local paths, breaking reload in container. Verifier trains, registers, reloads in clean directory.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
