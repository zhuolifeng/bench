# Task Blueprint: SLO burn-rate query mistake

Source spec number: 095
Category: Observability And Reliability

## Failure Design

PromQL query divides counters with mismatched labels. Verifier evaluates query on fixture TSDB data.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
