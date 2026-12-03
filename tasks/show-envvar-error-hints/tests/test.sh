#!/usr/bin/env bash
set -uo pipefail

cd /workspace/click
export PYTHONPATH="/workspace/click/src${PYTHONPATH:+:$PYTHONPATH}"

if python -m pytest \
    --ctrf /logs/verifier/ctrf.json \
    -rA \
    /workspace/click/tests \
    /tests/test_outputs.py
then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
