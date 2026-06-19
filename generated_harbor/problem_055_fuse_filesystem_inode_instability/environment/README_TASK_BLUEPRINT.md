# Task Blueprint: FUSE filesystem inode instability

Source spec number: 055
Category: Systems, Networking, And Storage

## Failure Design

Readdir returns changing inode numbers, breaking `rsync`. Verifier mounts filesystem and runs rsync consistency tests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
