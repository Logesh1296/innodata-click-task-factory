#!/usr/bin/env bash
set -euo pipefail

cd /workspace/click

git apply --check /solution/feature.patch
git apply /solution/feature.patch

python -m compileall -q src/click
