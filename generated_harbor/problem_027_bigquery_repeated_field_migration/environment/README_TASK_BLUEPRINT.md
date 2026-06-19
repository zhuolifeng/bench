# Task Blueprint: BigQuery repeated field migration

Source spec number: 027
Category: Data Engineering

## Failure Design

SQL migration changes array order and breaks downstream consumers. Verifier runs local SQL emulator or DuckDB equivalent and checks deterministic JSON.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
