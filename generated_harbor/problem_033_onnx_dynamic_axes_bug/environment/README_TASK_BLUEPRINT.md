# Task Blueprint: ONNX dynamic axes bug

Source spec number: 033
Category: Machine Learning And MLOps

## Failure Design

Exported model works for batch size 1 but fails for longer sequences. Verifier exports and runs ONNX Runtime on three shapes.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
