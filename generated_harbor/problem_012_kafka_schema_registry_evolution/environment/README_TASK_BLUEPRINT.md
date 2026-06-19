# Task Blueprint: Kafka schema registry evolution

Source spec number: 012
Category: Distributed Services And DevOps

## Failure Design

Avro consumer rejects backward-compatible messages because namespace resolution is wrong. Verifier sends old and new schema events and checks normalized output.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
