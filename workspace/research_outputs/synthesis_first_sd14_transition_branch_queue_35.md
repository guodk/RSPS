# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 34 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_closure_1.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_15.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 34

### R2 Boundary

The prior R2 boundary frequency hard core is closed.

The new selector

```text
q(s) =
  s^5
  + 37599629/5000 s^4
  + 200199547/20000 s^3
  + 100100999/10000 s^2
  + 729900183/100000 s
  + 89999101/1000000000
```

has strictly positive selector-side Hurwitz quantities and passes exact
Fraction/Bernstein replay on all 34 carried R2 boundary frequency residuals:

```text
4  peel-2 frequency residuals outside the P11 hard core,
14 peel-3 residuals outside P11_q31_h41_q31_h41,
16 hardbox children replacing P11_q31_h41_q31_h41.
```

The reproducer reports:

```text
ok_count = 34
fail_count = 0
```

Together with the 6 strict positives from peels 1-3, the current R2 boundary
frequency ledger has no remaining residual boxes.

### 100x

Split 13 processed the carried split-8 residual `S8_Q5_01_02_H4_02_03`.

```text
new selector-positive boxes: 4
new Hurwitz-empty boxes: 0
new mixed residuals: 12
local 100x certified positives: 124
high-side mixed residual count: 94
```

### Tail Lower

Split 15 continued the split-14 smallest tail-lower residual.

```text
new Hurwitz-empty tails: 4
no-improvement tail rows: 2
Hurwitz-positive lower prefixes tested: 6
selector-prefix promotions: 0
```

The new smallest residual is:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,44302337/8589934592],
  q2=[49/32768,200705/134217728],
  q3=[33/32768,135169/134217728],
  q5=[33/32768,67585/67108864],
  h4=[11/2000,old_tail_start].
```

## Current Local Residuals

### 000x R2 Boundary

Closed at the current ledger granularity.

```text
strict selector positives from peels 1-3: 6
new selector positives from selector_closure_1: 34
remaining R2 boundary frequency residuals: 0
```

### 000x R2 Mixed

Unchanged from queue 34:

```text
adopted R2 mixed positives: 21.

current residuals:
  3 frequency-unclosed Hurwitz-positive children from closure_10,
  20 k2,Delta4 mixed children from closures 10-12.

unexpanded closure-8 mixed parents:
  none.
```

### 000x R3_A

Unchanged from queue 34:

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  113 sixth-level residual boxes are carried.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

Updated by split 13:

```text
local 100x certified positives: 124.

high-side mixed residual count:
  94 = 16 split-9 residuals
       + 2 split-10 residuals
       + 7 split-11 residuals
       + 6 split-12 residuals
       + 12 split-13 residuals
       + 5 carried split-8 residuals
       + 9 carried split-7 residuals
       + 37 carried split-6 residuals.
```

### Tail Lower

Updated by split 15.  The smallest active residual is:

```text
q1=[169/32768,44302337/8589934592],
q2=[49/32768,200705/134217728],
q3=[33/32768,135169/134217728],
q5=[33/32768,67585/67108864],
h4=[11/2000,old_tail_start].
```

Four additional lower portions below the split-15 tail starts also remain
unresolved, as recorded in
`research_outputs/computation_first_sd14_transition_tail_lower_regions_split_15.md`.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved, but the previous main blocker
has changed.  The R2 boundary frequency hard core is closed by a concrete
rational selector.  The leading unresolved local mass is now:

```text
1. R2 mixed k2,Delta4/frequency residual ledger,
2. R3_A residual ledger,
3. 100x high-side mixed ledger,
4. tail-lower chain.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 mixed residual continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md` | Continue from the 20 smaller mixed children and 3 frequency children left by closures 10-12. |
| 2 | R3_A LLLH sixth-level residual batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md` | Start processing the 113 carried LLLH sixth-level residual boxes. |
| 3 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md` | Continue a lower-h carried split-8 or split-7 residual before returning to the split-9 all-high block. |
| 4 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md` | Continue the split-15 smallest residual, or try a selector retuning for the Hurwitz-positive lower prefixes. |
| 5 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_35.md
