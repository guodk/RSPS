# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates the local first-SD14 transition-band ledger after the
second 100x split, the second 000x upper split, and the third tail-lower split.
It is local `BND_(2,4)` evidence management only. The original fifth-order
interval-family problem still has no accepted global proof and no accepted
counterexample.

## Inputs Read

- `research_outputs/synthesis_first_sd14_transition_branch_queue_5.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_2.md`
- `research_outputs/computation_first_sd14_transition_qbits_0001_top_tail_refinement_2.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_2.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_3.md`

## New Evidence Since Queue 5

```text
0001:
  R1_final closed. Therefore qbit 0001 on
  [252223/40000000,252224/40000000] is locally closed.

000x R2:
  15 b_new positive low-h q split boxes.
  3 k2,Delta4 Hurwitz-empty boxes around the known top collar.

000x R3:
  qbit 0000 first unit [252883/40000000,252884/40000000] passes with b_7299.
  Additional positive prefix passes through
  69603195299230093/10995116277760000000.
  3 Hurwitz-empty tail stair boxes close the high tail from S17 to tau.

100x:
  16 new STAIR16 positive boxes.
  Remaining 32 REM16 residuals are still k2,Delta4 mixed.
  h4/q5 probes on highest rows produced no promoted child.

tail lower:
  27 new k2,Delta4 Hurwitz-empty rows.
  Directional q3/q2 splits now outperform deeper all-coordinate collars.
  1111:C_q1 unit 0 remains the first q-upper-complement blocker.
```

## Current Local Residuals

### 000x

R1 is closed. Remaining 000x residuals are exactly those listed in
`computation_first_sd14_transition_qbits_000x_upper_residual_split_2.md`:

```text
R2_low_HHHH.
R2_mid_1..R2_mid_4.
R2_top_1..R2_top_7.
R3_A.
R3_B1..R3_B4.
R3_C1..R3_C4.
```

The most direct next target is `R2_low_HHHH`, because the same q-tail pattern
has repeatedly been closed by q split plus an adjusted selector or by
approaching a Hurwitz-empty collar. The second target is `R3_A`, the h gap
between the positive prefix and the first empty stair.

### 100x

The 100x residual is now

```text
R1000_REM16_R00..R15,
R1001_REM16_R00..R15.
```

Repeated staircase refinement is making progress but increases the residual
count. The next pass should test a different decomposition:

```text
1. Resolve several REM16 rows by triangular/staircase aggregation if possible.
2. Split along h4 only after narrowing q2/q3 enough to avoid mixed Delta4.
3. Test whether a non-rectangular monotone Delta4 boundary can be converted
   into a finite rectangular certificate with fewer boxes.
```

### Tail Lower

The tail lower residuals are:

```text
0100,0101,0010,0011: q3L_q2L_U5dir and lower h portions below promoted starts.
1100,1101,1010,1011: q3L_q2L_U3dir and lower h portions below promoted starts.
1111:C_q1 unit 0 lower h residual, then unit 1..10 lower residuals.
```

The next direction remains q3/q2 directed splitting, not deeper symmetric
all-coordinate collars.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Close `000x` remaining upper residuals | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_3.md` | Start with `R2_low_HHHH` and `R3_A`; promote exact positive/empty boxes or give smaller residuals. |
| 2 | Change strategy for `100x` REM16 rows | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_3.md` | Avoid only doubling staircase; try aggregation, monotone-boundary decomposition, and targeted selector changes. |
| 3 | Continue tail-lower directed split | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_4.md` | Handle q3L_q2L residuals and 1111:C_q1 unit 0 lower h blocker. |
| 4 | Local transition-band checksum | Sketcher/Computation Auditor | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Run only after the active residual files shrink the remaining list enough for deterministic overlap accounting. |
| 5 | Source/vertex/assembly bridge | Source/Sketcher | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Direct-P5, Kharitonov vertex, selected-leaf, strictness, and local-to-original bridge obligations. |

## Non-Use Rules

- No fixed-selector failure is target obstruction evidence.
- No Hurwitz-empty local pruning is a global counterexample.
- No local positive box is proof-level until selected-leaf, vertex, source,
  overlap, checksum, and assembly bridges are audited.
- Full `BND_(2,4)` and the full original problem remain open.

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_6.md
