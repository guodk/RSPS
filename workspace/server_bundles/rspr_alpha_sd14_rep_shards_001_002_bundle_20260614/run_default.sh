#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
CHUNKSIZE="${CHUNKSIZE:-32}"
PROGRESS_EVERY="${PROGRESS_EVERY:-10000}"
SELECTED_MODE="${SELECTED_MODE:-filter}"
PARENT_SELECTED_MODE="${PARENT_SELECTED_MODE:-filter}"
SHARDS="${SHARDS:-001,002}"
OUTPUT="research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shards_001_002_batch_server.md"

ARGS=(
  --workers "${WORKERS}"
  --chunksize "${CHUNKSIZE}"
  --selected-mode "${SELECTED_MODE}"
  --parent-selected-mode "${PARENT_SELECTED_MODE}"
  --shards "${SHARDS}"
  --progress-every "${PROGRESS_EVERY}"
  --output "${OUTPUT}"
)

if [[ "${WRITE_ROWS:-0}" == "1" ]]; then
  ARGS+=(--rows-jsonl "${OUTPUT%.md}.rows.jsonl")
fi

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_alpha_sd14_rep_shards_server_parallel.py "${ARGS[@]}"
