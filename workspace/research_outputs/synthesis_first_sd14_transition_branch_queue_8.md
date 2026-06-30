# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 7 with the staged `000x` split 4 packet.  It is
local `BND_(2,4)` first-SD14 transition-band evidence only, not a global proof,
not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_7.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md`

## New Evidence Since Queue 7

```text
000x:
  R2_low_residual_hL/hH advanced by 30 new b_7299 positive boxes.
  The only remaining R2 low residuals are:
    HHHH_hL,
    HHHH_hH.

  R3_A second-level q split advanced by 47 new b_7299 positive boxes.
  Remaining R3_A residuals are 193 second-level q boxes listed in split 4.
  The split-4 file is staged: it records the residual list and representative
  high-corner blocker rows, but does not transcribe the full 193-row per-child
  blocker table.
```

No queue-7 `100x` or tail-lower residual was changed by this update.

## Current Local Residuals

### 000x

Closed or advanced:

```text
0001 on [252223/40000000,252224/40000000] is closed.
R2_low_HHHH has been reduced through split 3 and split 4 to two highest-corner
residuals.
R3_A has 1 first-level positive q child and 47 second-level positive q boxes.
```

Remaining:

```text
R2 low:
  HHHH_hL,
  HHHH_hH.

R3_A:
  193 second-level q residual boxes listed in
  computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md.

Carried unchanged from split 2:
  R2_mid_1..R2_mid_4.
  R2_top_1..R2_top_7.
  R3_B1..R3_B4.
  R3_C1..R3_C4.
```

Next local action:

```text
1. Continue q-first splitting only on R2 HHHH_hL and HHHH_hH.
2. For R3_A, either append the full 193-row blocker table or continue from the
   exact residual list, preferably in parent-label batches.
```

### 100x

Unchanged from queue 7.  The active residuals are the six structured residuals
from `100x` split 3 plus the unchanged REM16 rows listed in queue 7.  The next
useful direction is still a prefix/staircase or local `k2,Delta4` boundary
certificate, not uniform row-suffix refinement.

### Tail Lower

Unchanged from queue 7 pending `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_5.md`.

Current first priorities remain:

```text
1111:C_q1_unit_00_q1L_q3L_q2L.
U5/U3 q3L_q2L_q1L_q5L strips.
lower h portions below promoted tail starts.
```

## BND_(2,4) Leaf Status

From the original leaf perspective, the leaf is still not solved.  The current
work has continued to shrink one local first-SD14 transition-band obstruction,
but the remaining local residuals above must still be closed or emptily pruned
before any local checksum or BND_(2,4) assembly bridge can be asserted.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Continue `000x` split 5 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md` | Close or shrink R2 `HHHH_hL/hH`; process R3_A residuals in batches. |
| 2 | Finish tail-lower split 5 | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_5.md` | Stage exact progress for `C_q1_unit_00` and U5/U3 `q1L_q5L` strips. |
| 3 | Structural 100x split 4 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md` | Prefix/staircase or exact local Delta4-boundary certificates. |
| 4 | Local transition-band checksum | Computation Auditor | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after residuals above are closed or small enough for deterministic accounting. |
| 5 | BND_(2,4) leaf assembly bridge | Sketcher/Source | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Selected-leaf, four-vertex, strictness, alpha-boundary, and local-to-leaf obligations. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_8.md
