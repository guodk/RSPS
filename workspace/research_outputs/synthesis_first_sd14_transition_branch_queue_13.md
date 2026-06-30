# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 12 with the R2 highest-corner boundary diagnostic.
It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_12.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md`

## New Evidence Since Queue 12

```text
R2 highest-corner diagnostic:
  The k2,Delta4 mixed row is concentrated at the all-high q and high-h corner.
  For hL, only 2 of 64 coordinate endpoints are negative.
  For hH, only 4 of 64 coordinate endpoints are negative.
  The tensor-Bernstein lower and upper extrema occur at endpoint rows:
    lower (4,2,2,2,2,2,0),
    upper (0,0,0,0,0,0,0).
  The all-high q corner changes sign across hL and is already negative across
  hH.
```

Interpretation:

```text
The q-only recurrence is valid staged progress but should not be the main
route to closure.  It predictably promotes non-high q children and leaves the
next all-high q child.  The next useful step is a finite q/h boundary or shape
certificate for local k2,Delta4.
```

## Current Local Residuals

### 000x

```text
R2 low:
  HHHH_hL and HHHH_hH with q endpoints
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384].
  These now require a specialized q/h boundary certificate, not blind q-only
  recursion.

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
The first C_q1 low-low branch was advanced by split 5.
The smallest C_q1 branch remains q5L_q1L_q3L_q2L with
  h4=[11/2000,old_tail_start].
U5/U3 q1L_q5L carried strips remain unprocessed in this checkpoint.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  Current work has identified
the next structural blocker more sharply, but the local first-SD14
transition-band still has open residuals in `000x`, `100x`, and tail lower.
Leaf closure still requires full residual closure, deterministic
overlap/checksum, and the selected-leaf/vertex/strictness/local-to-leaf
assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Specialized R2 `k2,Delta4` boundary checker | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_2.md` | Cache substituted Bernstein tensor; produce finite q/h staircase empty/positive cover or smaller residual list. |
| 2 | Continue R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_2.md` | Process the 85 third-level residuals or the 179 unprocessed second-level boxes in small parent batches. |
| 3 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_6.md` | Continue q5/q1/q3/q2 directed split in the smallest C_q1 residual. |
| 4 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 5 | 100x split-4 residual checksum and next blocks | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md` | Subtract 32 boxes; continue low-row prefix blocks and handle zero-prefix rows with q5/h4 or Delta4-shape route. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_13.md
