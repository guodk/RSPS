#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-4}"
CHUNKSIZE="${CHUNKSIZE:-8}"
LIMIT="${LIMIT:-100}"
PROGRESS_EVERY="${PROGRESS_EVERY:-20}"
OUTPUT="research_outputs/smoke_alpha_sd14_rep_shards_001_002_first${LIMIT}.md"

SOURCE_HASH=0 PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_alpha_sd14_rep_shards_server_parallel.py \
  --workers "${WORKERS}" \
  --chunksize "${CHUNKSIZE}" \
  --selected-mode filter \
  --parent-selected-mode filter \
  --shards 001,002 \
  --limit "${LIMIT}" \
  --progress-every "${PROGRESS_EVERY}" \
  --output "${OUTPUT}"
