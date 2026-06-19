# Task Blueprint: TCP proxy half-close bug

Source spec number: 057
Category: Systems, Networking, And Storage

## Failure Design

Proxy drops response body when upstream half-closes. Verifier sends crafted socket sequence and checks bytes.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
