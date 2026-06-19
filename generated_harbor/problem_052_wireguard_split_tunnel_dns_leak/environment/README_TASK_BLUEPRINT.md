# Task Blueprint: WireGuard split tunnel DNS leak

Source spec number: 052
Category: Systems, Networking, And Storage

## Failure Design

DNS queries bypass tunnel due to resolv.conf update order. Verifier inspects routes and runs DNS query capture.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
