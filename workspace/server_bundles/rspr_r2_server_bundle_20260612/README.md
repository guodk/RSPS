# RSPR Server Bundle

This is a minimal standalone bundle for the R2 closure-17 mixed-residual
parallel computation.  It does not require copying the full RSPR workspace.

## Contents

- `research_outputs/run_r2_server_parallel.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md`
- `tools/rspr_bernstein.py`

The runner uses only Python standard-library modules plus the local
`tools/rspr_bernstein.py`.

## Recommended Run

From this bundle directory on the 128-core server:

```bash
bash run_default.sh
```

By default this runs the currently unprocessed closure-17 mixed residual rows
41-140, split in `q1`, with selected-leaf constrained certificates enabled:

```text
mode=closure
direction=q1
start-row=41
count=100
workers=120
max-depth=24
constrained=true
```

The main output will be:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md
```

Copy that output file back to the original machine for audit.

## Direction Probe

To compare all split directions on all 140 closure-17 mixed residual rows:

```bash
bash run_direction_all.sh
```

The output will be:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_direction_all.md
```

## Manual Examples

Run rows 21-40 only:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_server_parallel.py \
  --mode closure --direction q1 --start-row 21 --count 20 \
  --workers 120 --max-depth 24 --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows21_40.md
```

Run all 140 rows:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_server_parallel.py \
  --mode closure --direction q1 --all \
  --workers 120 --max-depth 24 --constrained \
  --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows1_140.md
```

## What To Bring Back

Bring back the generated `research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_*.md`
files.  They are computation evidence packets, not final proof artifacts; they
still need local Computation Auditor review before proof use.
