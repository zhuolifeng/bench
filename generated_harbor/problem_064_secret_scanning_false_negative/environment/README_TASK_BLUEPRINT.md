# Task Blueprint: Secret scanning false negative

Source spec number: 064
Category: Security, Compliance, And Forensics

## Failure Design

Scanner ignores multiline private keys in YAML blocks. Fix parser. Verifier scans fixtures and checks exact findings.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
