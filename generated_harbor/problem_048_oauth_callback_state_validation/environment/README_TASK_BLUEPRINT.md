# Task Blueprint: OAuth callback state validation

Source spec number: 048
Category: Web And API Engineering

## Failure Design

App validates state before URL decoding, rejecting valid callbacks with special chars. Verifier runs callback cases and invalid attack cases.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
