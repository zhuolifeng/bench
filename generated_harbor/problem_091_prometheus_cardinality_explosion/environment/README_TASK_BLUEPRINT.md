# Task Blueprint: Prometheus cardinality explosion

Source spec number: 091
Category: Observability And Reliability

## Failure Design

Metrics include user IDs as labels and overload query. Fix instrumentation. Verifier checks scraped label sets.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
