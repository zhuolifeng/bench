# Task Blueprint: WebSocket reconnection replay

Source spec number: 046
Category: Web And API Engineering

## Failure Design

Client resends acknowledged messages after reconnect. Fix ack tracking. Verifier simulates disconnect and checks server log.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
