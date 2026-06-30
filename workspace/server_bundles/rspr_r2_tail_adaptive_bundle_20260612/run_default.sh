#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
DEPTH_REPLAY_MAX_DEPTH="${DEPTH_REPLAY_MAX_DEPTH:-42}"
SPLIT_MAX_DEPTH="${SPLIT_MAX_DEPTH:-38}"
DIRECTION="${DIRECTION:-all}"
PROGRESS_EVERY="${PROGRESS_EVERY:-200}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_adaptive_probe_server_parallel.py \
  --mode frequency-depth \
  --direction all \
  --workers "${WORKERS}" \
  --max-depth "${DEPTH_REPLAY_MAX_DEPTH}" \
  --constrained \
  --progress-every "${PROGRESS_EVERY}" \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_depth${DEPTH_REPLAY_MAX_DEPTH}.md" \
  "$@"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_adaptive_probe_server_parallel.py \
  --mode frequency-split \
  --direction "${DIRECTION}" \
  --workers "${WORKERS}" \
  --max-depth "${SPLIT_MAX_DEPTH}" \
  --constrained \
  --progress-every "${PROGRESS_EVERY}" \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_${DIRECTION}_depth${SPLIT_MAX_DEPTH}.md" \
  "$@"
