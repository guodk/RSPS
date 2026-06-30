#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

WORKERS="${WORKERS:-120}"
LEVELS="${LEVELS:-10}"
MAX_DEPTH="${MAX_DEPTH:-32}"

PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_frequency_tail_server_parallel.py \
  --levels "${LEVELS}" \
  --workers "${WORKERS}" \
  --max-depth "${MAX_DEPTH}" \
  --constrained \
  --output "research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels${LEVELS}_depth${MAX_DEPTH}.md"
