# Task Blueprint: NFS stale file handle recovery

Source spec number: 054
Category: Systems, Networking, And Storage

## Failure Design

File watcher crashes after server restart. Fix reopen logic. Verifier restarts NFS service and checks processed files.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
