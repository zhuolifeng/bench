# Task Blueprint: Docker Compose startup race

Source spec number: 015
Category: Distributed Services And DevOps

## Failure Design

API starts before migrations and caches a failed connection forever. Fix health checks and retry logic. Verifier starts stack from scratch and calls endpoints.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
