# Task Blueprint: File permission hardening regression

Source spec number: 067
Category: Security, Compliance, And Forensics

## Failure Design

Setup script grants group write on private key directory. Verifier checks mode bits and service startup.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
