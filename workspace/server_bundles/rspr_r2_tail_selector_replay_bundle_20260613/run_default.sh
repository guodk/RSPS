#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
MAX_DEPTH="${MAX_DEPTH:-42}"
SELECTOR_SET="${SELECTOR_SET:-midpoint}"
PROGRESS_EVERY="${PROGRESS_EVERY:-100}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_replay_server_parallel.py \
  --selector-set "${SELECTOR_SET}" \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --check-hurwitz \
  --progress-every "${PROGRESS_EVERY}" \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_selector_replay_${SELECTOR_SET}_depth${MAX_DEPTH}.md" \
  "$@"
