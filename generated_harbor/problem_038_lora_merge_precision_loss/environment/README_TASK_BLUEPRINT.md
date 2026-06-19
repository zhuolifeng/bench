# Task Blueprint: LoRA merge precision loss

Source spec number: 038
Category: Machine Learning And MLOps

## Failure Design

Adapter merge casts base weights to fp32 and exceeds memory. Fix dtype handling. Verifier checks dtype and small inference equality.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
