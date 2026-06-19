# Spark partition pruning regression

You are working in a broken terminal task environment. Diagnose the issue, modify the files in the environment, and produce the final artifacts required by the verifier.

## Scenario

Query scans all partitions because date strings are cast late. Fix query and metadata handling. Verifier checks output and physical plan.

## Expected Work

- Inspect the project layout and failing behavior before editing files.
- Identify the root cause rather than bypassing the verifier.
- Apply the smallest robust fix that makes the intended behavior pass.
- Run the relevant local checks before finishing.

## Completion Signal

The task is complete when `/tests/test.sh` exits with status 0 and writes `1` to `/logs/verifier/reward.txt`.
