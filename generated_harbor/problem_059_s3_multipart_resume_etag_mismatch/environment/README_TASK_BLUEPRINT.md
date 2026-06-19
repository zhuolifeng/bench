# Task Blueprint: S3 multipart resume ETag mismatch

Source spec number: 059
Category: Systems, Networking, And Storage

## Failure Design

Downloader resumes parts but validates composite ETag incorrectly. Verifier uses local S3 mock and corrupts one part.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
