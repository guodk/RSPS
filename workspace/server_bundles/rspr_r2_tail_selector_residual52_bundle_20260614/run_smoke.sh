#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-2}"
MAX_DEPTH="${MAX_DEPTH:-10}"
CANDIDATE_MODE="${CANDIDATE_MODE:-focused}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_residual52_synthesis_server_parallel.py \
  --candidate-mode "${CANDIDATE_MODE}" \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --limit 2 \
  --check-hurwitz \
  --progress-every 1 \
  --output "research_outputs/smoke_r2_tail_selector_residual52_synthesis_${CANDIDATE_MODE}_first2_depth${MAX_DEPTH}.md"
