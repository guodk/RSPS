#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-2}"
MAX_DEPTH="${MAX_DEPTH:-12}"
SELECTOR_SET="${SELECTOR_SET:-midpoint}"
PROGRESS_EVERY="${PROGRESS_EVERY:-1}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_replay_server_parallel.py \
  --selector-set "${SELECTOR_SET}" \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --check-hurwitz \
  --progress-every "${PROGRESS_EVERY}" \
  --limit 3 \
  --output "research_outputs/smoke_r2_tail_selector_replay_${SELECTOR_SET}_first3_depth${MAX_DEPTH}.md" \
  "$@"
