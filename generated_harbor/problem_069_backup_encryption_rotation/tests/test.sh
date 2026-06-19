#!/bin/bash
set -euo pipefail

pytest /tests/test_outputs.py -rA
_EXIT_CODE=$?
mkdir -p /logs/verifier
if [ $_EXIT_CODE -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
exit $_EXIT_CODE
