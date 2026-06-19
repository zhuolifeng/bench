# Task Blueprint: Airflow backfill idempotency

Source spec number: 022
Category: Data Engineering

## Failure Design

DAG reruns duplicate downstream records when backfilled. Fix task boundaries and natural keys. Verifier runs two DAG intervals twice and checks row counts.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
