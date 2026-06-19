# Task Blueprint: Alert deduplication bug

Source spec number: 093
Category: Observability And Reliability

## Failure Design

Alertmanager grouping key includes volatile annotation. Fix rules. Verifier replays alerts and checks notification count.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
