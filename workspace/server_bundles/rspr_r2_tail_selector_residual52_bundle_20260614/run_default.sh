#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
MAX_DEPTH="${MAX_DEPTH:-46}"
CANDIDATE_MODE="${CANDIDATE_MODE:-focused}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_residual52_synthesis_server_parallel.py \
  --candidate-mode "${CANDIDATE_MODE}" \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --check-hurwitz \
  --progress-every 5 \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_residual52_synthesis_${CANDIDATE_MODE}_depth${MAX_DEPTH}.md"
