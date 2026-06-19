# Node ESM/CJS package boundary

You are working in a broken terminal task environment. Diagnose the issue, modify the files in the environment, and produce the final artifacts required by the verifier.

## Scenario

Package works in ts-node but fails after build due to conditional exports. Verifier runs unit tests and installed-package smoke test.

## Expected Work

- Inspect the project layout and failing behavior before editing files.
- Identify the root cause rather than bypassing the verifier.
- Apply the smallest robust fix that makes the intended behavior pass.
- Run the relevant local checks before finishing.

## Completion Signal

The task is complete when `/tests/test.sh` exits with status 0 and writes `1` to `/logs/verifier/reward.txt`.
