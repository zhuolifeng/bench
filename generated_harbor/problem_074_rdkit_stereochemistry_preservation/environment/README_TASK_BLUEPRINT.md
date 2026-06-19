# Task Blueprint: RDKit stereochemistry preservation

Source spec number: 074
Category: Scientific And Numerical Computing

## Failure Design

Conversion script strips stereochemistry on round trip. Verifier checks canonical SMILES with stereochemistry.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
