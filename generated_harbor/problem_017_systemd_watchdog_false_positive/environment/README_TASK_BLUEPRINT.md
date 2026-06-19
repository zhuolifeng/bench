# Task Blueprint: Systemd watchdog false positive

Source spec number: 017
Category: Distributed Services And DevOps

## Failure Design

Service sends watchdog notifications before readiness. Fix readiness ordering. Verifier runs under systemd-in-container and checks state transitions.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
