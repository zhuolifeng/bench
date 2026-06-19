# Task Blueprint: SQLite WAL backup corruption

Source spec number: 056
Category: Systems, Networking, And Storage

## Failure Design

Backup script copies DB without WAL checkpoint. Fix online backup method. Verifier restores backup and runs integrity check.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
