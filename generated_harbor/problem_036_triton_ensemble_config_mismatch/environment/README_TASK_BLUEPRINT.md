# Task Blueprint: Triton ensemble config mismatch

Source spec number: 036
Category: Machine Learning And MLOps

## Failure Design

Preprocessor output tensor name differs from model input. Verifier starts Triton and sends inference requests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
