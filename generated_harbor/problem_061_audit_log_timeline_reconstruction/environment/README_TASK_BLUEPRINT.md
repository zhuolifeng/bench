# Task Blueprint: Audit log timeline reconstruction

Source spec number: 061
Category: Security, Compliance, And Forensics

## Failure Design

Multiple rotated logs use mixed time zones and missing sequence numbers. Produce a normalized incident timeline. Verifier checks ordered JSON.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
