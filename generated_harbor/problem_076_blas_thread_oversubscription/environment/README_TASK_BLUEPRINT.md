# Task Blueprint: BLAS thread oversubscription

Source spec number: 076
Category: Scientific And Numerical Computing

## Failure Design

Benchmark is slower because nested multiprocessing and BLAS threads conflict. Verifier checks runtime threshold and env settings.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
