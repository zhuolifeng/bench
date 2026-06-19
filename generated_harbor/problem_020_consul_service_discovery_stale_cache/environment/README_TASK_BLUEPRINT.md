# Task Blueprint: Consul service discovery stale cache

Source spec number: 020
Category: Distributed Services And DevOps

## Failure Design

Client never invalidates cached endpoints after leader failover. Verifier kills one backend and checks recovery without restart.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
