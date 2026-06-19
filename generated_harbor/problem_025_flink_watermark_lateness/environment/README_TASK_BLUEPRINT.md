# Task Blueprint: Flink watermark lateness

Source spec number: 025
Category: Data Engineering

## Failure Design

Windowed aggregation loses events arriving within allowed lateness due to event-time parsing bug. Verifier replays event log and checks final windows.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
