# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 17 with the local R2 threshold diagnostic and the
next R2 monotone-boundary closure packet:

- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_threshold_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_4.md`

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 17

```text
R2 threshold diagnostic:
  Whole-box b_7299 frequency positivity fails on the queue-17 HHHH box through
  depth 24.
  The simple linear-in-h4 threshold test F=A h4+B with the P=A^2 D(-B/A)<0
  condition makes partial progress but does not close all u slabs.
  The high-frequency endpoint has A-sign degeneracy near u=1, while the
  mid-frequency blocker persists near u roughly 0.491.
  Therefore this threshold test is not yet terminal evidence.

R2 closure 4:
  Starting from the queue-17 HHHH residual, two full q-staircase rounds and
  part of a third round were certified.
  A third-round q5-low mixed slab was then split by a nested q/q/h staircase.
  15 exact positive boxes were promoted with b_7299.
  The single R2 residual is replaced by two smaller mixed residuals.
```

## Current Local Residuals

### 000x

```text
R2 low monotone boundary:
  C_all_high_q5H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[346111/67108864,169/32768],
    q2=[100351/67108864,49/32768],
    q3=[67583/67108864,33/32768],
    q5=[69631/67108864,17/16384],
    h4=[3941/625000,2017799/320000000].
    mixed k2,Delta4 rows remain.

  M_RES_q1H_q2H_q3H_h4H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[692223/134217728,169/32768],
    q2=[200703/134217728,49/32768],
    q3=[135167/134217728,33/32768],
    q5=[34815/33554432,69631/67108864],
    h4=[4035591/640000000,2017799/320000000].
    mixed k2,Delta4 rows remain.

R3_A:
  unchanged from queue 17:
    82 unprocessed third-level residual boxes,
    7 fourth-level residual boxes from the LLLH prefix,
    179 unprocessed second-level boxes.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

```text
Unchanged from queue 17:
  33 certified positives total in this area;
  R1000_REM16_R08_RES_LOWQ3_RIGHT,
  R1000_REM16_R08_RES_HIGHQ3_ALL,
  three zero-prefix mixed blockers,
  higher REM16 rows and carried split-4 remainders.
```

### Tail Lower

```text
Unchanged from queue 17:
  smallest C_q1 branch after split 7:
    q1=[169/32768,173057/33554432],
    q2=[49/32768,785/524288],
    q3=[33/32768,529/524288],
    q5=[33/32768,265/262144],
    h4=[11/2000,old_tail_start].
  plus lower h portions below promoted starts and carried U5/U3 strips.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The R2 low monotone-boundary
blocker is no longer a single HHHH child, but two smaller mixed children remain
and other zones are still open.  Leaf closure still requires:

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
| 1 | R2 two-child continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_5.md` | Process `C_all_high_q5H` and `M_RES_q1H_q2H_q3H_h4H` separately with q/h threshold staircase; avoid retrying whole-box b_7299 or the unsplit A-sign/P threshold test. |
| 2 | Continue R3_A mixed-level batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md` | Process the seven LLLH fourth-level residuals or the next HLLL third-level residual block. |
| 3 | 100x shape route for mixed blockers | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md` | Use q5/h4 or local Delta4-shape splits on zero-prefix rows and the two R08 remainders. |
| 4 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_8.md` | Continue q5/q1/q3/q2 directed split in the new smallest C_q1 residual; seek a positive-selector lower box or stronger shape route. |
| 5 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_18.md
