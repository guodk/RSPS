#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
PYTHON="${PYTHON:-python3}"

PYTHONDONTWRITEBYTECODE=1 "$PYTHON" research_outputs/run_r2_server_parallel.py \
  --mode direction \
  --all \
  --workers "$WORKERS" \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_direction_all.md

