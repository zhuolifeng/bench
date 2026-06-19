# Task Blueprint: Logrotate copytruncate loss

Source spec number: 060
Category: Systems, Networking, And Storage

## Failure Design

High-volume writer loses lines during rotation. Fix rotation strategy or reopen signal. Verifier writes numbered logs and checks continuity.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
