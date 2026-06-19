# Task Blueprint: Backup encryption rotation

Source spec number: 069
Category: Security, Compliance, And Forensics

## Failure Design

Restore fails for archives encrypted with previous key version. Fix key lookup. Verifier restores old and new archives.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
