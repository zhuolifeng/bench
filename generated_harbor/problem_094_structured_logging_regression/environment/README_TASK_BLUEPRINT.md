# Task Blueprint: Structured logging regression

Source spec number: 094
Category: Observability And Reliability

## Failure Design

JSON logs become invalid when exception messages contain newlines. Verifier parses every log line as JSON.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
