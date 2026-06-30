# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 8 with tail-lower split 5.  It is local
`BND_(2,4)` first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_8.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_5.md`

## New Evidence Since Queue 8

```text
tail lower:
  The first priority residual C_q1_unit_00_q1L_q3L_q2L was split in q5.
  q5H promoted a better k2,Delta4 Hurwitz-empty tail row.
  q5L was then split by q1/q3/q2; three of those four cells promoted better
  k2,Delta4 Hurwitz-empty tail rows.
  The low-low-low q5L cell did not improve beyond the imported tail start.
  No positive selector box was promoted in this staged tail packet.
```

Queue-8 `000x` and `100x` residuals are unchanged by this update.

## Current Local Residuals

### 000x

Current status remains:

```text
R2 low:
  HHHH_hL,
  HHHH_hH.

R3_A:
  193 second-level q residual boxes listed in
  computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md.

Carried unchanged:
  R2_mid_1..R2_mid_4.
  R2_top_1..R2_top_7.
  R3_B1..R3_B4.
  R3_C1..R3_C4.
```

### 100x

Current status remains the queue-7/8 status:

```text
6 structured residuals from the split-3 row-block promotions.
29 unchanged REM16 carry-forward rows.
```

The next route should use prefix/staircase or exact local `k2,Delta4` boundary
certificates, not uniform row-suffix refinement.

### Tail Lower

The first priority branch has advanced but remains open.

Current smallest tail residual:

```text
C_q1_unit_00_q1L_q3L_q2L_q5L_q1L_q3L_q2L:
  q1=[169/32768,43265/8388608],
  q2=[49/32768,197/131072],
  q3=[33/32768,133/131072],
  q5=[33/32768,67/65536],
  h4=[11/2000,72985053911527275800097/11529215046068469760000000].
```

Other tail residuals remain:

```text
Lower h portions below the four improved split-5 tail starts.

Other 1111:C_q1_unit_00 lower residuals from split 4:
  C_q1_unit_00_q1H,
  C_q1_unit_00_q1L_q3H,
  C_q1_unit_00_q1L_q3L_q2H.

U5 q-residual:
  q3L_q2L_q1L_q5L_U5dir for qbits 0100,0101,0010,0011.

U3 q-residual:
  q3L_q2L_q1L_q5L_U3dir for qbits 1100,1101,1010,1011.

Lower h portions below all promoted starts in split 4.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current packets keep
shrinking local first-SD14 transition-band residuals, but a leaf solution still
requires all current residuals to be certified positive or Hurwitz-empty, then
a deterministic overlap/checksum pass and a selected-leaf/vertex/strictness
assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Continue `000x` split 5 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md` | Close/shrink R2 `HHHH_hL/hH`; process R3_A residuals in batches. |
| 2 | Continue tail-lower split 6 | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_6.md` | Start with the new low-low-low q5L residual; then return to split-4 C_q1 and U5/U3 carried residuals. |
| 3 | Structural 100x split 4 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md` | Prefix/staircase or exact local Delta4-boundary certificates. |
| 4 | Local transition-band checksum | Computation Auditor | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after residuals above are closed or small enough for deterministic accounting. |
| 5 | BND_(2,4) leaf assembly bridge | Sketcher/Source | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Selected-leaf, four-vertex, strictness, alpha-boundary, and local-to-leaf obligations. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_9.md
