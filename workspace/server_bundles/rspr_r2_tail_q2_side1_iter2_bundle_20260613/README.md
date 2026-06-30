# RSPR R2 q2 Side-1 Frequency Tail Iter2 Bundle

This standalone bundle continues from the audited q2-side1 depth40 split
report
`computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`.
It targets only the 4096 `frequency_residual` rows with
`direction=q2; side=1` in that report.

It does not require copying the full RSPR workspace.

## Contents

- `research_outputs/run_r2_tail_q2_side1_iter2_probe_server_parallel.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_frequency_split_all_depth40.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_split_all_depth40_audit_1.md`
- `tools/rspr_bernstein.py`

The runner uses only Python standard-library modules plus the local
`tools/rspr_bernstein.py`.

## Current Tail Universe

The input depth40 q2-side1 report has 24573 total `frequency_residual`
children across the five directions. This bundle intentionally filters to:

```text
source direction: q2
source side: 1
selected frequency residual leaves: 4096
```

This is local computation evidence only. Bring the generated Markdown reports
back for a fresh Computation Auditor review before proof use.

## Recommended Run

From this bundle directory on the 128-core server:

```bash
bash run_default.sh
```

Defaults:

```text
WORKERS=120
MAX_DEPTH=42
DIRECTION=all
```

The default split probe checks `4096 * 5 * 2 = 40960` children and writes:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_frequency_split_all_depth42.md
```

## Optional Depth Replay

To replay the 4096 q2-side1 residual leaves without splitting:

```bash
bash run_depth.sh
```

Defaults:

```text
WORKERS=120
MAX_DEPTH=46
```

## More Aggressive Split

```bash
bash run_aggressive.sh
```

Defaults:

```text
WORKERS=120
MAX_DEPTH=46
DIRECTION=all
```

## Smoke Test

Before a long run, check the local Python setup:

```bash
bash run_smoke.sh
```

This checks the first two q2-side1 residual leaves only.

## Return Files

Copy the generated files matching

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q2_side1_iter2_*.md
```

back to the original machine for audit.
