# Task Blueprint: OpenTelemetry trace context loss

Source spec number: 092
Category: Observability And Reliability

## Failure Design

Async worker starts new traces instead of continuing parent context. Verifier inspects exported spans.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
