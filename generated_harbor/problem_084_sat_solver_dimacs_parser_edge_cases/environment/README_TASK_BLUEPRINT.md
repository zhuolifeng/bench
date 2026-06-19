# Task Blueprint: SAT solver DIMACS parser edge cases

Source spec number: 084
Category: Algorithmic And Formal Tasks

## Failure Design

Parser mishandles comments after clauses. Verifier runs generated DIMACS cases and expected assignments.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
