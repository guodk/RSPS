#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-$(nproc)}"
CHUNK_SIZE="${CHUNK_SIZE:-1000}"

uv run python tools/run_exact_matrix_lp.py \
  --max-combos 0 \
  --workers "$WORKERS" \
  --chunk-size "$CHUNK_SIZE" \
  --prefilter none \
  --progress-every 50 \
  --report research_outputs/exact_matrix_lp_fixed_projection_report.md \
  --certificate research_outputs/exact_matrix_lp_fixed_projection_certificate.json

uv run python tools/verify_exact_matrix_certificate.py \
  --certificate research_outputs/exact_matrix_lp_fixed_projection_certificate.json
