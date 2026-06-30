#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
MIXED_MAX_DEPTH="${MIXED_MAX_DEPTH:-24}"
FREQ_DEPTH="${FREQ_DEPTH:-30}"
FREQ_SPLIT_MAX_DEPTH="${FREQ_SPLIT_MAX_DEPTH:-28}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode mixed-direction-closure \
  --direction all \
  --workers "${WORKERS}" \
  --max-depth "${MIXED_MAX_DEPTH}" \
  --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_mixed_direction_closure_all.md

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode frequency-depth \
  --direction all \
  --workers "${WORKERS}" \
  --max-depth "${FREQ_DEPTH}" \
  --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth${FREQ_DEPTH}.md

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode frequency-split \
  --direction all \
  --workers "${WORKERS}" \
  --max-depth "${FREQ_SPLIT_MAX_DEPTH}" \
  --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth${FREQ_SPLIT_MAX_DEPTH}.md
