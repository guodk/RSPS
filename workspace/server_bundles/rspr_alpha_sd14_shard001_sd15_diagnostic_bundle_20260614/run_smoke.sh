#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

export WORKERS="${WORKERS:-2}"
export CHUNKSIZE="${CHUNKSIZE:-8}"
export WINDOWS="${WINDOWS:-1:128}"
export FULL_SHARD_DIGEST="${FULL_SHARD_DIGEST:-0}"
export SELECTOR_SET="${SELECTOR_SET:-none}"
export PROGRESS_EVERY="${PROGRESS_EVERY:-64}"
export OUTPUT="${OUTPUT:-research_outputs/smoke_alpha_sd14_shard001_sd15_diagnostic.md}"
export JSONL="${JSONL:-research_outputs/smoke_alpha_sd14_shard001_sd15_diagnostic.rows.jsonl}"

python3 research_outputs/run_alpha_sd14_shard001_sd15_diagnostic.py
