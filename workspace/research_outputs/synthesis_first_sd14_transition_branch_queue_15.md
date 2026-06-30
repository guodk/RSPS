# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 14 with staged results from R2 monotone boundary
closure, R3_A batch 2, and tail-lower split 6.  It is local `BND_(2,4)`
first-SD14 transition-band evidence only.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_14.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_2.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_6.md`

## New Evidence Since Queue 14

```text
R2 monotone boundary:
  Exact h-threshold quadratic was derived for k2,Delta4.
  A low-h Hurwitz-positive slice was certified.
  Whole low-h slice did not pass b_7299 as one box.
  First-level q staircase promoted 15/16 q children with b_7299.
  The remaining R2 obligation is the explicit HHHH monotone boundary box.

R3_A batch 2:
  Conservative checkpoint only.
  No new exact replay completed.
  The 85 third-level residual queue from batch 1 remains active.

Tail lower split 6:
  The smallest C_q1 low-low branch promoted 4 new k2,Delta4 empty tail rows.
  No positive selector box was promoted.
  The low-low-low branch remains open, and lower h portions below new starts
  remain open.
```

## Current Local Residuals

### 000x

```text
R2 low monotone boundary:
  HHHH child:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[10815/2097152,169/32768],
    q2=[3135/2097152,49/32768],
    q3=[2111/2097152,33/32768],
    q5=[2175/2097152,17/16384],
    h4=[3941/625000,2017799/320000000].
  Use the existing strict monotonicity and h-threshold formulas; do not return
  to blind q-only recursion.

R3_A:
  85 third-level residuals from processed parents LLLH, HLLL, HLLH.
  179 unprocessed second-level boxes.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

```text
32 split-4 prefix/row-block positives.
Remainders after subtracting those boxes.
Three explicit zero-prefix mixed blockers:
  R1000_R07_RES_LOW_RIGHT,
  R1000_R07_RES_HIGH_ALL,
  R1001_REM16_R07.
Higher REM16 rows not reached by the low-row prefix pass.
```

### Tail Lower

```text
Smallest C_q1 branch after split 6:
  q5L_q1L_q3L_q2L lower h residual:
    q1=[169/32768,86529/16777216],
    q2=[49/32768,393/262144],
    q3=[33/32768,265/262144],
    q5=[33/32768,133/131072],
    h4=[11/2000,old_tail_start].

Lower h portions below the four newly promoted split-6 starts remain open.

Carried unchanged:
  other C_q1_unit_00 lower residuals from split 5,
  U5 q3L_q2L_q1L_q5L strips for 0100,0101,0010,0011,
  U3 q3L_q2L_q1L_q5L strips for 1100,1101,1010,1011,
  lower h portions below split-4 and split-5 starts.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The local transition-band
work has made substantial progress and the R2 high-corner blocker now has an
exact monotone-boundary formulation, but open residuals remain in `000x`,
`100x`, and tail lower.  Leaf closure still requires:

```text
1. close or emptily prune all residuals listed above;
2. run deterministic overlap/checksum for the local transition-band partition;
3. record selected-leaf, vertex, strictness, alpha-boundary, and
   local-to-BND_(2,4) assembly bridge obligations.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 HHHH monotone boundary closure | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_2.md` | Exact h-threshold/staircase certificate with exact fractions for positive rectangles and empty rectangles. |
| 2 | Continue R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_3.md` | Process 85 third-level residuals or 179 unprocessed second-level boxes in small batches. |
| 3 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_7.md` | Continue q5/q1/q3/q2 directed split in the smallest C_q1 residual. |
| 4 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 5 | 100x split-4 residual checksum and next blocks | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md` | Subtract 32 boxes; continue low-row prefix blocks and handle zero-prefix rows with q5/h4 or Delta4-shape route. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_15.md
