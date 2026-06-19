# Task Blueprint: Tokenizer special-token drift

Source spec number: 031
Category: Machine Learning And MLOps

## Failure Design

Fine-tuning script loads base tokenizer and corrupts label alignment. Fix tokenizer loading and config. Verifier checks encoded labels and a tiny training step.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
