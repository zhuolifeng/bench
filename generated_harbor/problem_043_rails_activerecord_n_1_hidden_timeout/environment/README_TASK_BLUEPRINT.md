# Task Blueprint: Rails ActiveRecord N+1 hidden timeout

Source spec number: 043
Category: Web And API Engineering

## Failure Design

Endpoint passes small tests but times out on realistic fixtures. Fix eager loading. Verifier checks query count and response JSON.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
