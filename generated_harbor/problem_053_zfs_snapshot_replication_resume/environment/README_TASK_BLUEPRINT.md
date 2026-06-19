# Task Blueprint: ZFS snapshot replication resume

Source spec number: 053
Category: Systems, Networking, And Storage

## Failure Design

Interrupted send resumes from wrong snapshot token. Fix script state handling. Verifier simulates interruption and verifies datasets.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
