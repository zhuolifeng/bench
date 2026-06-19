# Task Blueprint: Spark partition pruning regression

Source spec number: 021
Category: Data Engineering

## Failure Design

Query scans all partitions because date strings are cast late. Fix query and metadata handling. Verifier checks output and physical plan.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
