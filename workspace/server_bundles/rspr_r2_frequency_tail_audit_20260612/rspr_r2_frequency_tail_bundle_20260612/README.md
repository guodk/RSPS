# RSPR R2 Frequency Tail Server Bundle

This standalone bundle continues from the audited R2 remaining-residual run.
It targets only the four `q1` side-1 frequency residual children left after
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_server_audit_1.md`.

It does not require copying the full RSPR workspace.

## Contents

- `research_outputs/run_r2_frequency_tail_server_parallel.py`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md`
- `tools/rspr_bernstein.py`

The runner parses exactly the `frequency_residual` lines with
`direction=q1; side=1` from the input report, uniformly subdivides each parent
in `q1`, and runs exact Bernstein selector checks.

## Recommended Run

From this bundle directory on the 128-core server:

```bash
bash run_default.sh
```

Defaults:

```text
WORKERS=120
LEVELS=10
MAX_DEPTH=32
```

This checks `4 * 2^10 = 4096` q1 leaves and writes:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_q1_levels10_depth32.md
```

Copy the generated `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_tail_*.md`
file back for audit.

## More Aggressive Run

If the default run still leaves residuals, run:

```bash
bash run_aggressive.sh
```

Defaults:

```text
WORKERS=120
LEVELS=14
MAX_DEPTH=36
```

This checks `4 * 2^14 = 65536` q1 leaves. The report may be large.

## Smoke Test

```bash
bash run_smoke.sh
```

This only checks one parent with no additional q1 subdivision and writes
`research_outputs/smoke_frequency_tail_one_depth8.md`.
