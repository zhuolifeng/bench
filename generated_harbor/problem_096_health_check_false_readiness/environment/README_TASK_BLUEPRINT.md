# Task Blueprint: Health check false readiness

Source spec number: 096
Category: Observability And Reliability

## Failure Design

App reports ready before background index build completes. Verifier polls readiness and sends early requests.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
