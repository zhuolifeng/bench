# Task Blueprint: Apache log anomaly triage

Source spec number: 068
Category: Security, Compliance, And Forensics

## Failure Design

Identify compromised endpoint from mixed access and error logs, then write structured report. Verifier validates report fields and evidence IDs.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
