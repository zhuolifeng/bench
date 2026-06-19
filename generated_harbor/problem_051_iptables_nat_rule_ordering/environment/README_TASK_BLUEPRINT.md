# Task Blueprint: iptables NAT rule ordering

Source spec number: 051
Category: Systems, Networking, And Storage

## Failure Design

Container egress works until VPN interface appears. Fix rule ordering and interface match. Verifier creates veth pairs and checks routing.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
