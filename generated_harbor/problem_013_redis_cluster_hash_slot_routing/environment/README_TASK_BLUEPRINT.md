# Task Blueprint: Redis cluster hash slot routing

Source spec number: 013
Category: Distributed Services And DevOps

## Failure Design

Client hashes keys with braces incorrectly, causing multi-key commands to fail. Verifier runs a three-node cluster and checks atomic updates.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
