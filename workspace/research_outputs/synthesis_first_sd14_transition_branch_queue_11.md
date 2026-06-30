# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 10 with `100x` structural split 4.  It is local
`BND_(2,4)` first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_10.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md`

## New Evidence Since Queue 10

```text
100x:
  32 new exact b_center positive prefix/row-block boxes were promoted.
  No candidate prefix/row-block box failed the full Hurwitz/frequency replay.
  No new Hurwitz-empty boxes were promoted.
  Three zero-prefix blockers remain explicitly mixed at k2,Delta4:
    R1000_R07_RES_LOW_RIGHT,
    R1000_R07_RES_HIGH_ALL,
    R1001_REM16_R07.
```

The useful strategy change is confirmed: low-row `100x` residuals are shrinking
by finite prefix/staircase blocks.  The zero-prefix rows should not be retried
by q2/q3 prefix-only refinement.

## Current Local Residuals

### 000x

Unchanged from queue 10:

```text
R2 low:
  HHHH_hL and HHHH_hH with q endpoints
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384].

R3_A:
  193 second-level q residual boxes from split 4.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

New positive boxes:

```text
32 prefix/row-block boxes listed in
computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md.
```

Remaining:

```text
1. Remainders after subtracting those 32 prefix/row-block boxes from the
   structured residuals and low REM16 rows.
2. Three zero-prefix mixed blockers:
     R1000_R07_RES_LOW_RIGHT,
     R1000_R07_RES_HIGH_ALL,
     R1001_REM16_R07.
3. Higher REM16 rows not reached by the low-row prefix pass.
```

Next 100x action:

```text
Run a deterministic residual checksum/subtraction for split-4 boxes, then
continue low-row remainders with 2--3 rectangle prefix blocks.  For zero-prefix
and high rows, combine q2/q3 with h4 and q5 splits or prove a local Delta4
shape certificate; do not repeat q2/q3 prefix-only refinement.
```

### Tail Lower

Unchanged from queue 10 pending:

```text
research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  This checkpoint records real
local progress in `100x`, but the local transition-band still has open
residuals in all three lanes: `000x`, `100x`, and tail lower.  Leaf closure
still requires full local residual closure, deterministic overlap/checksum,
and the selected-leaf/vertex/strictness/local-to-leaf assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 highest-corner boundary route | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md` | h-tail or Delta4-shape certificate replacing q-only recurrence. |
| 2 | Finish R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md` | Stage exact parent-batch counts and promoted/residual boxes. |
| 3 | Finish tail U5/U3 carried batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 4 | 100x split-4 residual checksum and next blocks | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md` | Subtract 32 boxes; continue low-row prefix blocks and handle zero-prefix rows with q5/h4 or Delta4-shape route. |
| 5 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_11.md
