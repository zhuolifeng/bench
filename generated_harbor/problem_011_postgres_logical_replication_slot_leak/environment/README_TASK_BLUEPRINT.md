# Task Blueprint: Postgres logical replication slot leak

Source spec number: 011
Category: Distributed Services And DevOps

## Failure Design

A service never advances replication acknowledgments after reconnect. Fix client state handling. Verifier runs producer, restarts consumer, and checks no duplicate rows.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
