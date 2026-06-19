# Task Blueprint: Chaos test cleanup leak

Source spec number: 099
Category: Observability And Reliability

## Failure Design

Fault injection script leaves tc netem rules after failure. Verifier interrupts script and checks network state restored.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
