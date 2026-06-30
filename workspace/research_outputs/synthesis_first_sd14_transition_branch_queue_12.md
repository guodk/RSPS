# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 11 with the staged `R3_A` residual batch 1.  It
is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_11.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md`

## New Evidence Since Queue 11

```text
000x R3_A:
  Three small-priority parents were processed:
    LLLH, HLLL, HLLH.
  14 second-level boxes were split into 224 q-grandchildren.
  139 q-grandchildren were promoted positive with b_7299.
  0 empty boxes were promoted.
  85 q-grandchildren remain mixed at k2,Delta4.
  179 input second-level R3_A boxes remain unprocessed.
```

No queue-11 `R2`, `100x`, `R2_mid/top`, `R3_B/C`, or tail residual was changed
by this update.

## Current Local Residuals

### 000x

```text
R2 low:
  HHHH_hL and HHHH_hH with q endpoints
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384].

R3_A:
  85 third-level q-grandchild residuals from processed parents
    LLLH, HLLL, HLLH.
  179 unprocessed second-level R3_A residual boxes.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

Current status from queue 11:

```text
32 new split-4 prefix/row-block positives.
Remainders after subtracting those boxes.
Three explicit zero-prefix mixed blockers:
  R1000_R07_RES_LOW_RIGHT,
  R1000_R07_RES_HIGH_ALL,
  R1001_REM16_R07.
Higher REM16 rows not reached by the low-row prefix pass.
```

### Tail Lower

Current status from queue 11:

```text
The first C_q1 low-low branch was advanced by split 5.
The smallest C_q1 branch is still
  q5L_q1L_q3L_q2L
with h4=[11/2000,old_tail_start].
U5/U3 q1L_q5L carried strips remain unprocessed in this checkpoint.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  This checkpoint has reduced
the `R3_A` subledger but still leaves open residuals in all three active
lanes.  Leaf closure still requires full local residual closure, deterministic
overlap/checksum, and the selected-leaf/vertex/strictness/local-to-leaf
assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 highest-corner boundary route | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md` | h-tail or Delta4-shape certificate replacing q-only recurrence. |
| 2 | Continue R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_2.md` | Process the 85 third-level residuals or the 179 unprocessed second-level boxes in small parent batches. |
| 3 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_6.md` | Continue the q5/q1/q3/q2 directed split in the smallest C_q1 residual. |
| 4 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 5 | 100x split-4 residual checksum and next blocks | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md` | Subtract 32 boxes; continue low-row prefix blocks and handle zero-prefix rows with q5/h4 or Delta4-shape route. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_12.md
