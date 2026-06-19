# Task Blueprint: DataLoader nondeterministic sharding

Source spec number: 039
Category: Machine Learning And MLOps

## Failure Design

Distributed workers repeat samples after resume. Verifier runs two-worker epoch before and after checkpoint.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
