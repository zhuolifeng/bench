# Task Blueprint: Kafka exactly-once sink recovery

Source spec number: 030
Category: Data Engineering

## Failure Design

Sink writes duplicate files after task restart because transaction IDs are unstable. Verifier injects failure and compares output manifests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
