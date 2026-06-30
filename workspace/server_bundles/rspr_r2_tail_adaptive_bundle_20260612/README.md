# RSPR R2 Frequency Tail Adaptive Probe Bundle

This standalone bundle continues from the audited R2 frequency-tail packet
`computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`.
It targets only the 4096 `frequency_residual` leaves left after the levels14
q1 subdivision run. It does not require copying the full RSPR workspace.

## Contents

- `research_outputs/run_r2_tail_adaptive_probe_server_parallel.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels14_depth36.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_server_audit_1.md`
- `tools/rspr_bernstein.py`

The runner uses only Python standard-library modules plus the local
`tools/rspr_bernstein.py`.

## Current Tail Universe

The input report contains exactly the audited levels14 residual tail:

```text
input frequency residual leaves: 4096
mixed residual leaves in this lane: 0
```

This bundle is local computation evidence only. Bring the generated Markdown
reports back for a fresh Computation Auditor review before proof use.

## Recommended Run

From this bundle directory on the 128-core server:

```bash
bash run_default.sh
```

Defaults:

```text
WORKERS=120
DEPTH_REPLAY_MAX_DEPTH=42
SPLIT_MAX_DEPTH=38
DIRECTION=all
```

The default run produces:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_depth42.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_frequency_split_all_depth38.md
```

The split probe checks `4096 * 5 * 2 = 40960` one-step children when
`DIRECTION=all`. It reports per-direction closure counts and a best direction
by closed-child count.

## More Aggressive Split

If the default split still leaves a large residual tail but one direction is
clearly best, you can either rerun that direction only:

```bash
DIRECTION=q2 bash run_aggressive.sh
```

or run all directions more deeply:

```bash
bash run_aggressive.sh
```

Defaults:

```text
WORKERS=120
MAX_DEPTH=42
DIRECTION=all
```

## Smoke Test

Before a long run, check the local Python setup:

```bash
bash run_smoke.sh
```

This checks the first few residual leaves only and writes a small
`research_outputs/smoke_tail_adaptive_split_*.md` file.

## Return Files

Copy the generated files matching

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_adaptive_*.md
```

back to the original machine for audit.
