# Computation / Route Diagnostic

Classification: `r2-mixed-delta4-threshold-sample-diagnostic`.

This diagnostic samples the first 8 `k2,Delta4` mixed residuals left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md`.
For each sampled residual, it searches a low-`h4` Hurwitz-positive prefix and a
high-`h4` Hurwitz-empty tail using exact Bernstein checks.

It is route evidence only.  It is not adopted as a closure ledger.

## Result

For the 8 sampled residuals:

```text
nontrivial Hurwitz-positive low-h prefixes found: 7
Hurwitz-empty high-h tails found: 0
whole-prefix frequency certificates found: 0
```

Representative behavior:

```text
c10_C_L_02_q3H_h4H_q30_h41:
  low-h positive prefix exists,
  but the whole prefix fails frequency replay at vertex k2,
  slab [8244047/16777216,515253/1048576].

c10_C_H_101_q3H_h4H_q31_h41:
  no nontrivial low-h positive prefix found at the sampled bisection depth,
  and no high-h empty tail was certified.
```

## Conclusion

The `k2,Delta4=0` threshold idea remains mathematically relevant, but a simple
prefix/tail split is not enough on the current 50-box ledger:

```text
1. high-h Hurwitz-empty tails did not appear in the sample;
2. low-h Hurwitz-positive prefixes still need frequency-compatible
   staircase splitting or stronger selector retuning.
```

The next R2 mixed work should not be a plain h-threshold-only split.  If R2 is
kept as the active branch, use a combined threshold-plus-frequency staircase
on a narrow subfamily rather than all 50 residuals at once.

R2_MIXED_DELTA4_THRESHOLD_SAMPLE_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_threshold_probe_2.md
