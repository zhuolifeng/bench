# Task Blueprint: IPv6 dual-stack bind regression

Source spec number: 058
Category: Systems, Networking, And Storage

## Failure Design

Service binds IPv4 only in container, failing IPv6 health checks. Verifier checks both `curl -4` and `curl -6`.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
