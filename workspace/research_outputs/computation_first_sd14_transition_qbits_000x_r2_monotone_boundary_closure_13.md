# Computation / Sketch Diagnostic

Classification: `partial-mixed-boundary-closure`.

This packet continues the current R2 mixed ledger from
`research_outputs/synthesis_first_sd14_transition_branch_queue_35.md`.

It is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not an obstruction, and not branch exhaustion.

## Selectors

In addition to the accepted selectors

```text
b_7299, b_001, b_0001,
```

this packet uses the R2-boundary selector from
`computation_first_sd14_transition_qbits_000x_r2_boundary_selector_closure_1.md`:

```text
r2_boundary_new =
  s^5
  + 37599629/5000 s^4
  + 200199547/20000 s^3
  + 100100999/10000 s^2
  + 729900183/100000 s
  + 89999101/1000000000.
```

It also uses one local R2-mixed selector:

```text
r2_mixed_d_1_50000 =
  s^5
  + 9399837/1250 s^4
  + 50049899/5000 s^3
  + 50050499/5000 s^2
  + 364948701/50000 s
  + 450991/5000000.
```

The local selector is

```text
b_7299 + (1/50000) *
  ((s^5+1000s^4+9000s^3+15000s^2+6000s+10) - b_7299).
```

Its selector-side Hurwitz quantities are strictly positive:

```text
a1 = 9399837/1250
a2 = 50049899/5000
a3 = 50050499/5000
a4 = 364948701/50000
a5 = 450991/5000000
a1*a2-a3 =
  470398329342713/6250000
Delta4(q) =
  97112098025726868695990107768087/39062500000000000
```

## Reproducer

The exact reproducer is:

```text
research_outputs/run_r2_monotone_boundary_closure_13.py
```

Run from the RSPR workspace as:

```text
env UV_CACHE_DIR=.uv-cache XDG_CACHE_HOME=.cache PYTHONDONTWRITEBYTECODE=1 \
  uv run --no-project --python-preference only-system \
  python research_outputs/run_r2_monotone_boundary_closure_13.py
```

## Result

The three closure-10 Hurwitz-positive frequency residuals are all promoted by
`r2_boundary_new`.

The twenty mixed residual parents from closures 10-12 were each split once in
`q3` and once in `h4`, giving 80 children.  Exact classification:

```text
frequency residual parents promoted: 3
mixed parents processed: 20
children checked from mixed parents: 80
new selector-positive children: 30
new Hurwitz-empty children: 0
new frequency residual children: 0
new k2,Delta4 mixed residual children: 50
```

The only frequency child produced by the first 80-child scan was
`c11_C_H_111_q3L_h4L_q31_h40`; it is promoted by the local selector
`r2_mixed_d_1_50000` on the full child box, so it is not carried as a residual.

## Ledger Update

Before this packet, the current R2 mixed ledger was:

```text
adopted positives: 21
frequency residuals: 3
k2,Delta4 mixed residuals: 20
```

After this packet:

```text
adopted positives: 54
frequency residuals: 0
k2,Delta4 mixed residuals: 50
```

The mixed residual count grows because 20 larger mixed boxes were replaced by
50 smaller mixed boxes and 30 certified-positive boxes.  This is a net coverage
advance, but it confirms that the remaining R2 mixed obstruction is now a
pure `k2,Delta4` high-corner chain rather than a frequency-selector issue.

## Restartable Next Step

The next R2 mixed packet should not prioritize frequency retuning.  It should
work directly on the 50 smaller `k2,Delta4` mixed boxes, preferably by a
Delta4 threshold/monotonicity certificate or by a targeted high-corner split
that avoids reprocessing already promoted low-side children.

R2_MONOTONE_BOUNDARY_CLOSURE_13_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md
