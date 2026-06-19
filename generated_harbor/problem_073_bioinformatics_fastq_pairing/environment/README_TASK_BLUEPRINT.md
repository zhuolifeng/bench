# Task Blueprint: Bioinformatics FASTQ pairing

Source spec number: 073
Category: Scientific And Numerical Computing

## Failure Design

Pipeline drops reads when filenames contain lane suffixes. Verifier processes sample directory and checks paired counts.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
