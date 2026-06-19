# Task Blueprint: Envoy mTLS SAN mismatch

Source spec number: 018
Category: Distributed Services And DevOps

## Failure Design

Sidecar rejects valid service certs because SAN matching uses DNS instead of URI. Verifier starts client/server and checks TLS handshake logs.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
