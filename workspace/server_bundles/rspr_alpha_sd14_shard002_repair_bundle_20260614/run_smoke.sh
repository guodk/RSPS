#!/usr/bin/env bash
set -euo pipefail

WORKERS="${WORKERS:-4}"
CHUNKSIZE="${CHUNKSIZE:-16}"
PROGRESS_EVERY="${PROGRESS_EVERY:-20}"
SELECTED_MODE="${SELECTED_MODE:-filter}"
PARENT_SELECTED_MODE="${PARENT_SELECTED_MODE:-skip}"

SOURCE_HASH=0 PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_alpha_sd14_shard002_repair_server_parallel.py \
  --workers "${WORKERS}" \
  --chunksize "${CHUNKSIZE}" \
  --progress-every "${PROGRESS_EVERY}" \
  --selected-mode "${SELECTED_MODE}" \
  --parent-selected-mode "${PARENT_SELECTED_MODE}" \
  --shards "002" \
  --limit 100 \
  --output research_outputs/smoke_alpha_sd14_shard002_repair_first100.md
