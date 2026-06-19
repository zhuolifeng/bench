# Task Blueprint: Policy-as-code exception scope

Source spec number: 070
Category: Security, Compliance, And Forensics

## Failure Design

OPA policy allows exception globally instead of one namespace. Verifier runs allowed and denied manifests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
