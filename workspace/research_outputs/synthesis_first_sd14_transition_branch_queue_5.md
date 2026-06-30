# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates the local first-SD14 transition-band ledger after the
new `100x`, `000x`, and tail-lower computation packets. It is from the
original problem perspective: the fifth-order interval-family problem still
has no accepted global proof and no accepted counterexample. This packet is
only local `BND_(2,4)` computation management.

## Inputs Read

- `research_outputs/synthesis_first_sd14_transition_branch_queue_4.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_high_q1_tail_split_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_remaining_h4_splits_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_1.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_1.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_2.md`
- `routes/computation_spr5_encoding_1.md`
- `sketch/routh_bnd24_alpha_exterior_plan_1.md`

## Local Ledger Update

The parent first-SD14 universe remains

```text
alpha in [4817457/102400000,12043643/256000000],
q1 in [21/4096,85/16384],
q2 in [3/2048,25/16384],
q3 in [1/1024,17/16384],
q5 in [1/1024,17/16384],
0 <= h4 <= 23/1000.
```

Already promoted local slabs/boxes from earlier packets remain in force:

```text
[0,11/2000] low positive slab,
[tau,23/1000] high Hurwitz-empty slab,
tau = 37320846802807/5368709120000000,
0000/0001 lower and centered positive strips,
0001 upper strip through 252223/40000000,
1000/1001 core positive strips and high-corner empty collars,
center W=11/2 box,
q-upper imported empty overlap.
```

New promoted evidence since branch queue 4:

```text
100x:
  14 new b_center positive staircase boxes:
  P1000_STAIR8_R0..R6 and P1001_STAIR8_R0..R6.

0001:
  6 positive boxes closing all of the HHHH first-level q subcell over
  [252223/40000000,252224/40000000] except its top q1/q2/q3/q5 subblock.
  A further local refinement recursively closes three rounds of 15/16
  top-tail children and two h4 lower halves, leaving R1_final.

tail lower:
  23 new promoted k2,Delta4<=0 Hurwitz-empty rows:
  U4/U5 for 0100,0101,0010,0011;
  U1/U2/U3 for 1100,1101,1010,1011;
  improved 1111 complement rows C_q2,C_q3,C_q5;
  q-upper overlap replay for Q+.
```

## Current Smallest Local Residuals

### 1. qbit `0001` Top Tail

The smallest explicitly isolated top-corner residual is

```text
R1_final:
alpha in [23522739980647/500000000000000,
          9409095992259/200000000000000],
q1 in [10815/2097152,169/32768],
q2 in [3135/2097152,49/32768],
q3 in [4223/4194304,33/32768],
q5 in [4351/4194304,17/16384],
h4 in [1008895/160000000,252224/40000000].
```

Recommended next action: continue h4 split first, then q3/q2 high-tail split,
using `b_7299` before the directional selector family.

### 2. qbit `0001` Next h4 Unit

The unit

```text
h4 in [252224/40000000,252225/40000000]
```

is open outside the known depth-15 upper q/h4 Hurwitz-empty collar. The
restartable complement pieces are `R2a` through `R2e` from
`computation_first_sd14_transition_qbits_000x_upper_residual_split_1.md`.

Recommended next action: widen the `k2,Delta4<=0` collar with non-diagonal
q-tail/h-tail levels; if stalled, test positive selectors on `R2a`.

### 3. qbit `0000` Beyond h4 Numerator `252883`

The residual is

```text
qbit = 0000,
q1 in [21/4096,169/32768],
q2 in [3/2048,49/32768],
q3 in [1/1024,33/32768],
q5 in [1/1024,33/32768],
h4 in [252883/40000000,tau].
```

The first unit `[252883/40000000,252884/40000000]` should be separated from
the later tail because the old selector has an actual fixed-selector frequency
blocker at `252884/40000000`.

### 4. `100x` Row-Suffix Residuals

The 100x high-q1 residual has been reduced to

```text
R1000_REM8_R0..R7,
R1001_REM8_R0..R7.
```

Each row-suffix remains mixed for the exact `k2,Delta4` Bernstein row:
lower coefficient negative and upper coefficient positive. Positive-selector
use therefore needs finer q2/q3 splitting, and high rows should combine q2/q3
with h4/q5 splits.

Recommended next action: 16 by 16 q2/q3 staircase refinement, starting with
row-prefix positives of approximate length `15-j` in q3 row `j`.

### 5. Tail Lower Regions

The lower tail is still not whole-qbit closed. Strongest current directions:

```text
0100,0101,0010,0011:
  U5 collars certified; complements should split q3 high-tail first,
  then q2 high-tail.

1100,1101,1010,1011:
  U1-U3 collars certified; continue with q3/q2 high-tail direction before
  only deepening all-coordinate collars.

1111:
  q-upper Q+ overlap and C_q2,C_q3,C_q5 have local empty tails;
  C_q1 is the first complement blocker.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Continue `0001` top-tail and next-unit closure | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_2.md` | Close or further isolate `R1_final`, `R2a-R2e`, and `0000` upper residual with exact positive/empty boxes. |
| 2 | Continue `100x` row-suffix staircase | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_2.md` | 16x16 q2/q3 refinement, with h4/q5 split on high rows and exact residual list if not closed. |
| 3 | Continue tail lower q3/q2 directed split | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_3.md` | Broader q3/q2 high-tail Hurwitz-empty rows and qbit `1111` C_q1 split. |
| 4 | q-upper complement and center-width cleanup | Computation Auditor | `research_outputs/computation_first_sd14_transition_qupper_complement_split_1.md` | Reconcile q-upper overlaps with tail-lower and center boxes. |
| 5 | Local transition-band checksum | Sketcher/Computation Auditor | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Deterministic coverage/overlap ledger after the active residual computations shrink enough. |
| 6 | Source/vertex/assembly bridge | Source/Sketcher | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Direct-`P^5`, Kharitonov vertex, selected-leaf, strictness, and local-to-original bridge obligations. |

## Non-Use Rules

- Fixed-selector frequency failures are local selector failures, not target
  obstruction evidence.
- Hurwitz-empty boxes only prune local selected first-SD14 boxes.
- Positive boxes are not proof-level until selected-leaf, vertex, source,
  overlap, checksum, and final assembly bridges are audited.
- This is not full `BND_(2,4)` closure, not global atlas closure, not a proof,
  not a counterexample, and not branch exhaustion.

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_5.md
