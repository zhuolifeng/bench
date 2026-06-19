# Task Blueprint: Node ESM/CJS package boundary

Source spec number: 044
Category: Web And API Engineering

## Failure Design

Package works in ts-node but fails after build due to conditional exports. Verifier runs unit tests and installed-package smoke test.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
