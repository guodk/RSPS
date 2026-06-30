# Computation / Route Diagnostic

Classification: `r2-mixed-h4-only-split-diagnostic`.

This diagnostic probes the 50 `k2,Delta4` mixed residuals left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md`.
Each residual was split once in `h4` only.

It is local route evidence only.  It is not adopted as a closure ledger,
not a global proof, not a counterexample, and not branch exhaustion.

## Result

The exact Fraction/Bernstein classification of the 100 `h4` children was:

```text
positive children: 12
Hurwitz-empty children: 0
frequency residual children: 2
k2,Delta4 mixed children: 86
```

The promoted positive children used the existing selector set from closure 13:

```text
b_7299,
b_001,
b_0001,
r2_boundary_new,
r2_mixed_d_1_50000.
```

Representative promoted rows:

```text
c10_C_L_02_q3H_h4H_q30_h41_h40: selector=b_001.
c10_M_L_03_q3H_h4H_q31_h41_h40: selector=r2_boundary_new.
c11_C_H_011_q3H_h4L_q31_h41_h40: selector=r2_boundary_new.
c11_C_H_110_q3H_h4H_q30_h41_h40: selector=b_001.
```

## Conclusion

The `h4`-only split is low-yield:

```text
50 mixed residuals -> 86 mixed + 2 frequency + 12 positive.
```

It should not be adopted as the next R2 mixed closure route.  The remaining
R2 mixed work should either:

```text
1. use an explicit `k2,Delta4=0` threshold/monotonicity certificate, or
2. switch to another ledger while this threshold method is formulated.
```

R2_MIXED_H4_ONLY_SPLIT_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14_h4_probe_1.md
