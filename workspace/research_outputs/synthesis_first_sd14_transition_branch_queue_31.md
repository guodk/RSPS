# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 30 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_12.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 30

```text
R2 boundary selector_lp_2:
  Built a finite support from the 15 peel_3 hard-core residuals on
  slab [31/64,1/2].
  Collected 23040 Bernstein linear inequalities.
  A multi-parameter projection reduced the worst defect from about -0.492
  to about -0.000514, but exact replay candidates still failed.
  This is not a Farkas certificate.

R2 mixed closure 12:
  Processed the three unexpanded M_H closure-8 parents:
    M_H_q1q2q3_101,
    M_H_q1q2q3_110,
    M_H_q1q2q3_111.
  Split each once in q3 and h4.
  Produced 7 selector-positive children and 5 k2,Delta4 mixed residuals.
  No frequency residuals and no Hurwitz-empty children were produced.

100x split 12:
  Processed another non-all-high lower-h4 carried split-8 residual.
  Split it into 16 q5/h4 children:
    10 selector-positive,
    0 Hurwitz-empty,
    6 k2,Delta4 mixed residuals.
```

## Current Local Residuals

### 000x R2 Boundary

The R2 frequency-boundary ledger is unchanged in coverage, but selector_lp_2
adds route evidence:

```text
6 strict selector-positive children have been promoted by peels 1 through 3.

Current residuals:
  4 frequency residuals from peel_2 outside the hard P11 core,
  15 frequency residuals from peel_3 inside the hard P11 core.
```

The finite-support retuning route remains open but unproven:

```text
selector_lp_2 did not find a feasible selector on the declared 23040-row
support and did not produce a Farkas certificate.  The hard row remains
concentrated at P11_q31_h41_q31_h41, k2, slab [31/64,1/2].
```

### 000x R2 Mixed

This queue adopts closure_12.  The original unexpanded closure-8 mixed parents
listed in queues 25-30 have all now been split at least once.

Adopted positive promotions from R2 mixed processing:

```text
closure_10: 6 selector-positive children.
closure_11: 8 selector-positive children.
closure_12: 7 selector-positive children.
total adopted R2 mixed positives: 21.
```

Current R2 mixed residual ledger:

```text
closure_10 residuals:
  3 frequency-unclosed Hurwitz-positive children,
  3 k2,Delta4 mixed children.

closure_11 residuals:
  12 k2,Delta4 mixed children.

closure_12 residuals:
  5 k2,Delta4 mixed children.

unexpanded closure-8 mixed parents:
  none.
```

Carried unchanged outside this local R2 boundary:

```text
R2_mid_1..R2_mid_4,
R2_top_1..R2_top_7,
R3_B1..R3_B4,
R3_C1..R3_C4.
```

### 000x R3_A

Unchanged from queue 30 while batch_11 is pending:

```text
LLLH:
  3 fifth-level residual boxes from batch 4 remain unprocessed.
  85 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 from batch 10.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

The local 100x certified-positive count is now:

```text
120 = 32 split-4 + 1 split-5 + 42 split-6
      + 6 split-7 + 6 split-8
      + 14 split-10 + 9 split-11 + 10 split-12.
```

The high-side mixed residual count is now:

```text
83 = 16 split-9 residuals
     + 2 split-10 residuals
     + 7 split-11 residuals
     + 6 split-12 residuals
     + 6 carried split-8 residuals
     + 9 carried split-7 residuals
     + 37 carried split-6 residuals.
```

Route note:

```text
The non-all-high split-8 continuation remains productive:
  split_10: 14/16 positive,
  split_11: 9/16 positive,
  split_12: 10/16 positive.
Continue lower-h carried split-8/split-7 residuals before returning to the
all-high split-9 block.
```

### Tail Lower

Unchanged from queue 30 while split_14 is pending.  The active smallest
unresolved residual is:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,11075585/2147483648],
  q2=[49/32768,50177/33554432],
  q3=[33/32768,33793/33554432],
  q5=[33/32768,16897/16777216],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current round is useful:
R2 mixed no longer has unexpanded closure-8 parents, and the 100x non-all-high
route keeps producing positive certificates.  The main unresolved structural
issue is still the R2 frequency-boundary hard core; selector_lp_2 shows the
finite-support route is close numerically but still uncertified.

Leaf closure still requires:

```text
1. close or emptily prune every residual listed above;
2. run a deterministic overlap/checksum for the local transition-band
   partition;
3. record selected-leaf, vertex, strictness, alpha-boundary, and
   local-to-BND_(2,4) assembly bridge obligations.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 boundary hard-box support/Farkas or isolation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_3.md` | Focus on `P11_q31_h41_q31_h41`; either bounded rational LP/Farkas on a declared support or further isolate the single hard box. |
| 2 | R2 mixed residual continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md` | Continue from the 20 smaller mixed children and 3 frequency children left by closures 10-12. |
| 3 | R3_A final LLLH fifth-level batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_11.md` | Integrate the running batch_11 if it returns. |
| 4 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md` | Continue another lower-h carried split-8/split-7 residual. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_14.md` | Integrate the running split_14 if it returns. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_31.md
