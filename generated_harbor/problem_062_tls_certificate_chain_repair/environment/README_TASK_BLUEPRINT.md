# Task Blueprint: TLS certificate chain repair

Source spec number: 062
Category: Security, Compliance, And Forensics

## Failure Design

Server presents leaf and root but misses intermediate. Fix chain bundle and reload. Verifier runs `openssl s_client` and HTTP request.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
