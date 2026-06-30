#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_frequency_tail_server_parallel.py \
  --levels 0 \
  --workers 2 \
  --max-depth 8 \
  --limit 1 \
  --constrained \
  --output research_outputs/smoke_frequency_tail_one_depth8.md
