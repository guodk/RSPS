# RSPR R2 Remaining Server Bundle

This standalone bundle continues from the audited rows 41..140 server result.
It does not require copying the full RSPR workspace.

## Contents

- `research_outputs/run_r2_remaining_server_parallel.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md`
- `tools/rspr_bernstein.py`

The runner uses only Python standard-library modules plus the local
`tools/rspr_bernstein.py`.

## Current Remaining Universe

The input packets contain 56 carried residual children:

```text
mixed residual children: 52
frequency residual children: 4
```

This bundle attacks exactly those carried residual children. It is local
computation evidence only. Bring the generated Markdown reports back for a
fresh Computation Auditor review before proof use.

## Recommended Run

From this bundle directory on the 128-core server:

```bash
bash run_default.sh
```

Defaults:

```text
WORKERS=120
MIXED_MAX_DEPTH=24
FREQ_DEPTH=30
FREQ_SPLIT_MAX_DEPTH=28
```

The default run produces:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_mixed_direction_closure_all.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth30.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md
```

Copy those generated `research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_*.md`
files back to the original machine for audit.

## Smoke Test

Before a long run, you can check the local Python setup:

```bash
bash run_smoke.sh
```

This writes two small `research_outputs/smoke_*.md` files.

## Manual Examples

Run only the 52 mixed residuals, all directions:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode mixed-direction-closure --direction all \
  --workers 120 --max-depth 24 --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_mixed_direction_closure_all.md
```

Replay only the 4 frequency residuals at deeper frequency depth:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode frequency-depth --direction all \
  --workers 120 --max-depth 30 --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth30.md
```

Split the 4 frequency residuals in all parameter directions:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py \
  --mode frequency-split --direction all \
  --workers 120 --max-depth 28 --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md
```
