# Task Blueprint: Hugging Face dataset cache collision

Source spec number: 035
Category: Machine Learning And MLOps

## Failure Design

Preprocessing cache is reused across incompatible configs. Verifier runs two configs and checks cache fingerprints.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
