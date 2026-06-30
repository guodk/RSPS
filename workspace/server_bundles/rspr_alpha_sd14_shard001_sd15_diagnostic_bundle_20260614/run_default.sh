#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

export WORKERS="${WORKERS:-120}"
export CHUNKSIZE="${CHUNKSIZE:-32}"
export WINDOWS="${WINDOWS:-1:20000,15990001:20000,31980001:20000}"
export FULL_SHARD_DIGEST="${FULL_SHARD_DIGEST:-1}"
export SELECTOR_SET="${SELECTOR_SET:-none}"
export PROGRESS_EVERY="${PROGRESS_EVERY:-5000}"
export OUTPUT="${OUTPUT:-research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard001_sd15_diagnostic.md}"
export JSONL="${JSONL:-research_outputs/routh_bnd24_alpha_exterior_strict_sd14_shard001_sd15_diagnostic.rows.jsonl}"

python3 research_outputs/run_alpha_sd14_shard001_sd15_diagnostic.py
