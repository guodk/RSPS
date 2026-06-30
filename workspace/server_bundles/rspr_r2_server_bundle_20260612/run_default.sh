#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
PYTHON="${PYTHON:-python3}"

PYTHONDONTWRITEBYTECODE=1 "$PYTHON" research_outputs/run_r2_server_parallel.py \
  --mode closure \
  --direction q1 \
  --start-row 41 \
  --count 100 \
  --workers "$WORKERS" \
  --max-depth 24 \
  --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md

