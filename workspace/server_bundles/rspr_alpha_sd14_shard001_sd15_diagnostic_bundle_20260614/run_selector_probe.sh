#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

export WORKERS="${WORKERS:-24}"
export CHUNKSIZE="${CHUNKSIZE:-4}"
export WINDOWS="${WINDOWS:-31999001:256}"
export FULL_SHARD_DIGEST="${FULL_SHARD_DIGEST:-0}"
export SELECTOR_SET="${SELECTOR_SET:-current}"
export SELECTOR_DEPTH="${SELECTOR_DEPTH:-12}"
export PROGRESS_EVERY="${PROGRESS_EVERY:-32}"
export OUTPUT="${OUTPUT:-research_outputs/selector_probe_alpha_sd14_shard001_sd15_diagnostic.md}"
export JSONL="${JSONL:-research_outputs/selector_probe_alpha_sd14_shard001_sd15_diagnostic.rows.jsonl}"

python3 research_outputs/run_alpha_sd14_shard001_sd15_diagnostic.py
