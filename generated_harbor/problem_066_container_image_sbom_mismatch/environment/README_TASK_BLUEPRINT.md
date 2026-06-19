# Task Blueprint: Container image SBOM mismatch

Source spec number: 066
Category: Security, Compliance, And Forensics

## Failure Design

Generated SBOM omits packages installed in later layer. Fix generation stage. Verifier compares package manager list to SBOM.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
