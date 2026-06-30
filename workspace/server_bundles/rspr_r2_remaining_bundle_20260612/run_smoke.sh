#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode mixed-direction-closure \
  --direction q1 \
  --workers 2 \
  --max-depth 8 \
  --limit 1 \
  --constrained \
  --output research_outputs/smoke_mixed_one_q1.md

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode frequency-depth \
  --direction all \
  --workers 2 \
  --max-depth 8 \
  --limit 1 \
  --constrained \
  --output research_outputs/smoke_frequency_one_depth8.md
