# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 28 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_3.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 28

```text
R2 boundary peels:
  peel_1 split the remaining frequency-boundary box in q3/h4:
    1 selector-positive child, 3 frequency residuals.
  peel_2 processed those 3 residuals:
    4 selector-positive children, 8 frequency residuals.
  peel_3 processed only the hard upper/upper part:
    1 selector-positive child, 15 frequency residuals.
  All peel children remain all-vertex Delta4-positive; this is a pure
  frequency-boundary issue under the tested selectors.

R3_A batch 9:
  Processed the next three LLLH fifth-level residual boxes.
  Replaced them by 48 sixth-level children:
    20 selector-positive,
    0 Hurwitz-empty,
    28 residual,
    0 frequency failures.

100x split 11:
  Processed another non-all-high lower-h4 carried split-8 residual
    S8_Q5_03_04_H4_01_02.
  Split it into 16 q5/h4 children:
    9 selector-positive,
    0 Hurwitz-empty,
    7 k2,Delta4 mixed residuals.
```

## Current Local Residuals

### 000x R2 Boundary

The original R2 frequency-boundary box has now produced 6 strict
selector-positive children across peels 1 through 3.  The current residual
boundary ledger is:

```text
4 frequency residuals from peel_2 outside the hard P11 core:
  P01_q3_0_h4_1_q30_h41,
  P01_q3_0_h4_1_q31_h40,
  P01_q3_0_h4_1_q31_h41,
  P10_q3_1_h4_0_q31_h41.

15 frequency residuals from peel_3 inside the hard P11 core:
  P11_q30_h40_q30_h41,
  P11_q30_h40_q31_h40,
  P11_q30_h40_q31_h41,
  P11_q30_h41_q30_h40,
  P11_q30_h41_q30_h41,
  P11_q30_h41_q31_h40,
  P11_q30_h41_q31_h41,
  P11_q31_h40_q30_h40,
  P11_q31_h40_q30_h41,
  P11_q31_h40_q31_h40,
  P11_q31_h40_q31_h41,
  P11_q31_h41_q30_h40,
  P11_q31_h41_q30_h41,
  P11_q31_h41_q31_h40,
  P11_q31_h41_q31_h41.
```

Route conclusion:

```text
Uniform q3/h4 peeling is productive on low-side strips but low-yield on the
closed upper/upper core:
  peel_1: 1/4 positive,
  peel_2: 4/12 positive,
  peel_3 hard core: 1/16 positive.

The next R2 boundary route should prioritize local selector retuning or a
finite-support LP/Farkas search on the smaller hard-core residuals, while
using q3/h4 peeling only to strip off low-side pieces.
```

The earlier naive `b5=0` weak selector route remains blocked by:

```text
vertex=k2,
slab=[31/64,1/2],
index=(1,1,1,1,1,1,2),
lower =
  -138587680883416553506369833761/
   281474976710656000000000000000.
```

### 000x R2 Mixed

Unchanged from queue 28:

```text
closure_10 + closure_11 adopted positives: 14.

closure_10 residuals:
  3 frequency-unclosed Hurwitz-positive children,
  3 k2,Delta4 mixed children.

closure_11 residuals:
  12 k2,Delta4 mixed children.

unexpanded closure-8 mixed parents:
  M_H_q1q2q3_101,
  M_H_q1q2q3_110,
  M_H_q1q2q3_111.
```

Carried unchanged outside this local R2 boundary:

```text
R2_mid_1..R2_mid_4,
R2_top_1..R2_top_7,
R3_B1..R3_B4,
R3_C1..R3_C4.
```

### 000x R3_A

```text
LLLH:
  6 fifth-level residual boxes from batch 4 remain unprocessed.
  73 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8,
    28 from batch 9.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

The local 100x certified-positive count is now:

```text
110 = 32 split-4 + 1 split-5 + 42 split-6
      + 6 split-7 + 6 split-8 + 14 split-10 + 9 split-11.
```

The high-side mixed residual count is now:

```text
78 = 16 split-9 residuals
     + 2 split-10 residuals
     + 7 new split-11 residuals
     + 7 carried split-8 residuals
     + 9 carried split-7 residuals
     + 37 carried split-6 residuals.
```

Route note:

```text
Continue lower-h carried split-8/split-7 residuals before returning to the
all-high split-9 block.  Split-10 had 14/16 positive yield; split-11 had 9/16.
The remaining children inside those processed parents form high-h4/high-q5
staircases.
```

### Tail Lower

Unchanged from queue 28 while split_13 is pending.  The active smallest
unresolved residual is:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,5537793/1073741824],
  q2=[49/32768,25089/16777216],
  q3=[33/32768,16897/16777216],
  q5=[33/32768,8449/8388608],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  This round improved the
local cover in R2 boundary, R3_A, and 100x, but it also clarified that the
hard R2 boundary corner is no longer efficiently handled by uniform q3/h4
subdivision alone.  Open residuals remain in R2 boundary, R2 mixed, R3_A,
100x, and tail lower.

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
| 1 | R2 boundary local selector/LP on hard core | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_1.md` | Use the smaller peel_3 hard-core residuals; uniform q3/h4 splitting is now low-yield. |
| 2 | R2 mixed remaining high-corner parents | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_12.md` | Process `M_H_q1q2q3_101`, `M_H_q1q2q3_110`, `M_H_q1q2q3_111`, or continue the high-h4 residuals from closure_10/11. |
| 3 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_10.md` | Integrate the running batch_10 if it returns; it should process the next three of the 6 remaining LLLH fifth-level boxes. |
| 4 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md` | Continue another lower-h carried split-8/split-7 residual. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_13.md` | Integrate the running split_13 if it returns; otherwise continue the q5-first/q1/q3/q2 pattern from split 12. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_29.md
