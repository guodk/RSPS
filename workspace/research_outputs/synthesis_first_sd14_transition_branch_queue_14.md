# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 13 with the exact R2 `k2,Delta4` monotonicity
certificate.  It is local `BND_(2,4)` first-SD14 transition-band evidence
only.  It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_13.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_2.md`

## New Evidence Since Queue 13

```text
R2 highest-corner:
  On the combined h box, k1/k3/k4 Delta4 rows are strictly positive.
  The only structural blocker is k2,Delta4.
  k2,Delta4 has strictly negative Bernstein derivative upper bounds in
  alpha,q1,q2,q3,q5,h4.
  Therefore k2,Delta4 is strictly decreasing on the R2 highest-corner box.
```

This turns the R2 residual from an indefinite q-only recursion into a monotone
sign-boundary problem.  The correct next step is an algebraic boundary split or
a finite rational staircase certificate using this monotonicity.

## Current Local Residuals

### 000x

```text
R2 low:
  one monotone k2,Delta4 boundary cell with q endpoints
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384],
    h4=[3941/625000,2017799/320000000].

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

Unchanged from queue 13:

```text
32 split-4 prefix/row-block positives.
Remainders after subtracting those boxes.
Three explicit zero-prefix mixed blockers.
Higher REM16 rows not reached by the low-row prefix pass.
```

### Tail Lower

Unchanged from queue 13:

```text
smallest C_q1 q5L/q1L/q3L/q2L branch remains open.
U5/U3 q1L_q5L carried strips remain unprocessed.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  However, the active blocker
has become more structured: R2 now has an exact monotonicity certificate and
should be attacked as a boundary/threshold cell rather than by blind
subdivision.  Full leaf closure still requires all local residuals to be
closed or pruned, followed by deterministic overlap/checksum and the
selected-leaf/vertex/strictness/local-to-leaf assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 monotone boundary closure | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_1.md` | Exact algebraic h-threshold or finite staircase certificate using the strict monotonicity rows. |
| 2 | Continue R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_2.md` | Process 85 third-level residuals or 179 unprocessed second-level boxes in small parent batches. |
| 3 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_6.md` | Continue q5/q1/q3/q2 directed split in the smallest C_q1 residual. |
| 4 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 5 | 100x split-4 residual checksum and next blocks | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md` | Subtract 32 boxes; continue low-row prefix blocks and handle zero-prefix rows with q5/h4 or Delta4-shape route. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_14.md
