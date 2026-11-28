#!/usr/bin/env bash
# Rebuild every output from the sourced data. Fails loudly if any data check fails.
set -euo pipefail
cd "$(dirname "$0")"
python validate.py
python analysis.py
python model.py
python benchmarks.py
