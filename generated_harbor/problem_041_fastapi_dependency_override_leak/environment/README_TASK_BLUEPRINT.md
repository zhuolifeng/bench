# Task Blueprint: FastAPI dependency override leak

Source spec number: 041
Category: Web And API Engineering

## Failure Design

Tests pass individually but fail together because dependency overrides persist. Fix lifecycle cleanup. Verifier runs randomized test order.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
