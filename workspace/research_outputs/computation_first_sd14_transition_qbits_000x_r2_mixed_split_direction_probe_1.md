# Computation / Route Diagnostic

Classification: `r2-mixed-k2-delta4-direction-diagnostic`.

This diagnostic probes the 50 `k2,Delta4` mixed residuals left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md`.
It is local first-SD14 transition-band route evidence only.  It is not adopted
as a closure ledger, not a global proof, not a counterexample, and not branch
exhaustion.

## Reproducer

The exact replay helper is:

```text
research_outputs/run_r2_mixed_split_direction_probe_1.py
```

Run from the RSPR workspace as:

```text
env UV_CACHE_DIR=.uv-cache XDG_CACHE_HOME=.cache PYTHONDONTWRITEBYTECODE=1 \
  PYTHONUNBUFFERED=1 uv run --no-project --python-preference only-system \
  python research_outputs/run_r2_mixed_split_direction_probe_1.py
```

The helper rebuilds the 50 closure-13 residuals by replaying the same parent
list and q3/h4 split used in closure 13.  It then tests one additional bisection
in each coordinate using the exact Bernstein lower/upper bounds of the known
blocker row `k2,Delta4`.

## Direction Counts

Each direction produces 100 children from the 50 residuals.

```text
q1: 22 k2-positive, 0 k2-empty, 78 mixed.
q2: 32 k2-positive, 0 k2-empty, 68 mixed.
q3:  7 k2-positive, 0 k2-empty, 93 mixed.
q5: 35 k2-positive, 0 k2-empty, 65 mixed.
h4: 14 k2-positive, 0 k2-empty, 86 mixed.
```

The best one-step direction is therefore `q5`.

## Consequence

The previous h4-only probe was low-yield because the current residuals are not
primarily separated by high-`h4` tails.  On the known blocker row, `q5` gives
the largest immediate conversion rate:

```text
50 mixed residuals --split q5--> 35 k2-positive children + 65 still mixed.
```

This is only a blocker-row diagnostic.  A closure packet must still run the
full all-vertex Hurwitz gate and compactified frequency positivity on the
`q5` children before adopting any positive boxes.

## Restartable Next Step

Use a formal `q5` split of the 50 closure-13 residuals as
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md`.
Expected useful yield is at most 35 selector-positive children unless additional
frequency selectors or multi-coordinate splits are introduced.

R2_MIXED_SPLIT_DIRECTION_PROBE_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_split_direction_probe_1.md
