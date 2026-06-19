# Task Blueprint: JWT key rotation compatibility

Source spec number: 063
Category: Security, Compliance, And Forensics

## Failure Design

Service rejects tokens signed by previous key during grace period. Fix JWKS cache and key selection. Verifier validates old/new tokens.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
