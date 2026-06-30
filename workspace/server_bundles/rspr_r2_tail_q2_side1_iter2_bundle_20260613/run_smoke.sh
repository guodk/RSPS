#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-4}"
MAX_DEPTH="${MAX_DEPTH:-12}"
LIMIT="${LIMIT:-2}"
PROGRESS_EVERY="${PROGRESS_EVERY:-10}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py \
  --mode frequency-split \
  --direction all \
  --source-direction q2 \
  --source-side 1 \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --limit "${LIMIT}" \
  --constrained \
  --progress-every "${PROGRESS_EVERY}" \
  --output "research_outputs/smoke_q2_side1_iter2_split_first${LIMIT}_depth${MAX_DEPTH}.md"
