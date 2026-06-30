#!/usr/bin/env bash
set -euo pipefail

WORKERS="${WORKERS:-120}"
CHUNKSIZE="${CHUNKSIZE:-32}"
PROGRESS_EVERY="${PROGRESS_EVERY:-10000}"
SELECTED_MODE="${SELECTED_MODE:-filter}"
PARENT_SELECTED_MODE="${PARENT_SELECTED_MODE:-skip}"
WRITE_ROWS="${WRITE_ROWS:-0}"

OUTPUT="research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard_002_repair_batch_server.md"
ARGS=(
  --workers "${WORKERS}"
  --chunksize "${CHUNKSIZE}"
  --progress-every "${PROGRESS_EVERY}"
  --selected-mode "${SELECTED_MODE}"
  --parent-selected-mode "${PARENT_SELECTED_MODE}"
  --shards "002"
  --output "${OUTPUT}"
)

if [[ "${WRITE_ROWS}" == "1" ]]; then
  ARGS+=(--rows-jsonl "research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard_002_repair_batch_server.rows.jsonl")
fi

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_alpha_sd14_shard002_repair_server_parallel.py "${ARGS[@]}"
