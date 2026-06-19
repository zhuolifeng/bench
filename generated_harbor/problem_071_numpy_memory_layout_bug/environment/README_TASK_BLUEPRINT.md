# Task Blueprint: NumPy memory layout bug

Source spec number: 071
Category: Scientific And Numerical Computing

## Failure Design

C extension assumes C-contiguous arrays and corrupts Fortran-order inputs. Verifier runs shape/layout cases under valgrind or assertions.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
