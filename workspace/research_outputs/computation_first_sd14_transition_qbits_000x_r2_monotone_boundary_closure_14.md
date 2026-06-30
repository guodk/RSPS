# Computation / Sketch Diagnostic

Classification: `partial-r2-mixed-q5-closure`.

This packet continues the current R2 mixed ledger from
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md`.
It is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not an obstruction, and not branch exhaustion.

## Input And Direction Choice

Closure 13 left:

```text
50 k2,Delta4 mixed residuals,
0 frequency residuals.
```

The direction diagnostic
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_split_direction_probe_1.md`
tested one more bisection in each coordinate on the known blocker row
`k2,Delta4`:

```text
q1: 22 k2-positive, 0 k2-empty, 78 mixed.
q2: 32 k2-positive, 0 k2-empty, 68 mixed.
q3:  7 k2-positive, 0 k2-empty, 93 mixed.
q5: 35 k2-positive, 0 k2-empty, 65 mixed.
h4: 14 k2-positive, 0 k2-empty, 86 mixed.
```

This packet therefore splits every closure-13 residual once in `q5`.

## Reproducer

Exact replay files:

```text
research_outputs/run_r2_monotone_boundary_closure_14.py
research_outputs/run_r2_monotone_boundary_closure_14.out
```

Run from the RSPR workspace as:

```text
env UV_CACHE_DIR=.uv-cache XDG_CACHE_HOME=.cache PYTHONDONTWRITEBYTECODE=1 \
  PYTHONUNBUFFERED=1 uv run --no-project --python-preference only-system \
  python research_outputs/run_r2_monotone_boundary_closure_14.py \
  > research_outputs/run_r2_monotone_boundary_closure_14.out
```

The replay rebuilds the 50 residuals from closure 13, bisects `q5`, then runs
the full all-vertex `Delta4` Hurwitz gate and compactified frequency positivity
against the closure-13 selector list.

## Result

The 50 residuals produce 100 `q5` children:

```text
selector-positive children: 34
Hurwitz-empty children: 0
frequency residual children: 1
k2,Delta4 mixed residual children: 65
```

Selector use among the 34 positives:

```text
b_7299:          23
b_001:            6
r2_boundary_new:  5
b_0001:           0
r2_mixed_d_1_50000: 0
```

No child is certified Hurwitz-empty.

## Frequency Residual

One Hurwitz-positive child was not closed by the existing selector set at
`max_depth=24`:

```text
c12_M_H_111_q3H_h4H_q30_h41_q50

q1=[5537791/1073741824,169/32768]
q2=[1605631/1073741824,49/32768]
q3=[2162687/2147483648,4325375/4294967296]
q5=[34815/33554432,139261/134217728]
h4=[3228477/512000000,2017799/320000000]
```

Its Hurwitz witness is positive:

```text
vertex k2, Delta4, idx (4,2,2,2,2,2,0),
89030199389765718842277168147451047477395077871072621449896093461447307/
7555786372591432341913600000000000000000000000000000000000000000000000000000000.
```

The best existing selector failure recorded in the replay is:

```text
r2_mixed_d_1_50000, vertex k2, hatF, idx (1,1,1,1,1,1,5),
slab [8244049/16777216,4122025/8388608], depth 24,
-185111656942450181063497408107775388167814497646294142627/
178405961588244985132285746181186892047843328000000000000000000000.
```

The follow-up depth probe
`research_outputs/run_r2_closure14_frequency_residual_probe_1.py` tested the
same selector set through depth 32 and did not close this box.

The split probe
`research_outputs/run_r2_closure14_frequency_residual_split_probe_1.py` found
that bisecting any of `q1,q2,q3,q5,h4` promotes the lower-side child but leaves
the upper-side child as a frequency residual.  Bisecting `alpha` promotes
neither child.  This points to a one-sided staircase near the high side of
these coordinates rather than a simple depth artifact.

## Ledger Update

Before this packet:

```text
adopted R2 mixed positives: 54
frequency residuals: 0
k2,Delta4 mixed residuals: 50
```

After this packet:

```text
adopted R2 mixed positives: 88
frequency residuals: 1
k2,Delta4 mixed residuals: 65
```

The residual count grows from 50 to 66 because each parent was split once in
`q5`, and 34 of the 100 children were certified positive.

## Restartable Next Step

The immediate R2 mixed blocker is the single frequency residual displayed
above.  A narrow staircase split in one of `q1,q2,q3,q5,h4` closes the low-side
half with existing selectors, but leaves the high-side half frequency-open.
If R2 remains active, continue with a targeted staircase on this one box or a
local selector retuning around `u approx 0.491`.

R2_MONOTONE_BOUNDARY_CLOSURE_14_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md
