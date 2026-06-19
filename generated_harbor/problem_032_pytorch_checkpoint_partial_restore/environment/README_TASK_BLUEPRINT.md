# Task Blueprint: PyTorch checkpoint partial restore

Source spec number: 032
Category: Machine Learning And MLOps

## Failure Design

Model loads without error but misses adapter weights due to prefix mismatch. Verifier checks parameter hashes and inference output.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
