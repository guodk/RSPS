#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-4}"

uv run python tools/run_exact_matrix_lp.py \
  --max-combos 5000 \
  --workers "$WORKERS" \
  --chunk-size 250 \
  --prefilter float \
  --progress-every 0 \
  --report research_outputs/smoke_exact_matrix_lp_fixed_projection_report.md \
  --certificate research_outputs/smoke_exact_matrix_lp_fixed_projection_certificate.json

uv run python tools/verify_exact_matrix_certificate.py \
  --certificate research_outputs/smoke_exact_matrix_lp_fixed_projection_certificate.json
