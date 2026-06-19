# Task Blueprint: dbt incremental merge bug

Source spec number: 023
Category: Data Engineering

## Failure Design

Incremental model drops late-arriving updates with equal timestamps. Fix merge key and ordering. Verifier runs seed, incremental update, and SQL assertions.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
