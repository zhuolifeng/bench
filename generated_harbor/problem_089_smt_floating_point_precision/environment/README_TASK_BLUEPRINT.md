# Task Blueprint: SMT floating-point precision

Source spec number: 089
Category: Algorithmic And Formal Tasks

## Failure Design

Real arithmetic model gives wrong answer for IEEE edge cases. Verifier checks NaN, signed zero, and overflow behavior.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
