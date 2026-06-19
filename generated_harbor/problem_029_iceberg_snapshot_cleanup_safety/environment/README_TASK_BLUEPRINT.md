# Task Blueprint: Iceberg snapshot cleanup safety

Source spec number: 029
Category: Data Engineering

## Failure Design

Cleanup script deletes active manifests after branch rollback. Verifier simulates snapshots and checks retained files.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
