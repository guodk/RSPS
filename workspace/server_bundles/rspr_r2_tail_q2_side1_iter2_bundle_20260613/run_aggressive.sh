#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
MAX_DEPTH="${MAX_DEPTH:-46}"
DIRECTION="${DIRECTION:-all}"
PROGRESS_EVERY="${PROGRESS_EVERY:-200}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py \
  --mode frequency-split \
  --direction "${DIRECTION}" \
  --source-direction q2 \
  --source-side 1 \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --constrained \
  --progress-every "${PROGRESS_EVERY}" \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_${DIRECTION}_depth${MAX_DEPTH}.md" \
  "$@"
