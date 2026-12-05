#!/usr/bin/env bash
set -euo pipefail

cd /workspace/click

echo "Applying line-preserving help text formatting fix..."

git apply --check /solution/feature.patch
git apply /solution/feature.patch

python -m compileall -q src/click

echo "Reference implementation applied successfully."
