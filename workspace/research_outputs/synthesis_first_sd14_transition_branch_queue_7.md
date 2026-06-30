# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates the local first-SD14 transition-band ledger after
`000x` split 3, `100x` split 3, and tail-lower split 4.  It is local
`BND_(2,4)` evidence management only.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

Timestamp: `2026-06-06T18:15:16Z`.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_6.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_3.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_3.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_4.md`

## New Evidence Since Queue 6

```text
000x:
  R2_low_HHHH advanced by 45 new b_7299 positive boxes.
  Remaining from that parent is reduced to two high-q residuals:
    R2_low_residual_hL, R2_low_residual_hH.
  R3_A advanced by one b_7299 positive q-child LLLL.
  Remaining from R3_A is the other 15 q-split labels.

100x:
  Strategy changed from uniform staircase refinement to row-block/prefix
  aggregation.
  5 new b_center positive row-block boxes were certified:
    P1000_R00_BLOCK_Q3_000_003_Q2_FULL,
    P1000_R00_BLOCK_Q3_003_005_Q2_000_006,
    P1000_R00_BLOCK_Q3_005_008_Q2_000_003,
    P1000_R07_BLOCK_Q3_000_002_Q2_000_001,
    P1001_R00_BLOCK_Q3_000_004_Q2_000_004.
  R12-R15 q2/q3/h4 probes produced no positive or empty child; all remained
  k2,Delta4 mixed.

tail lower:
  20 new k2,Delta4 Hurwitz-empty split rows were certified.
  The first blocker is still the lower h part of 1111:C_q1_unit_00, especially
  C_q1_unit_00_q1L_q3L_q2L.
  No new positive selector box was certified in this packet.
```

## Current Local Residuals

### 000x

The `0001` strip `[252223/40000000,252224/40000000]` remains closed by
`computation_first_sd14_transition_qbits_0001_top_tail_refinement_2.md`.

New and carried residuals are:

```text
R2_low_residual_hL.
R2_low_residual_hH.

R3_A residual labels:
  LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
  HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL, HHHH.

Carried unchanged from split 2:
  R2_mid_1..R2_mid_4.
  R2_top_1..R2_top_7.
  R3_B1..R3_B4.
  R3_C1..R3_C4.
```

Active follow-up file:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md
```

### 100x

The 100x residual is no longer represented only by all REM16 rows, because
split 3 promoted five row-block certificates.  The priority residual list is:

```text
Structured residuals from promoted row blocks:
  R1000_R00_RES_MID_RIGHT,
  R1000_R00_RES_TOP_RIGHT,
  R1000_R07_RES_LOW_RIGHT,
  R1000_R07_RES_HIGH_ALL,
  R1001_R00_RES_LOW_RIGHT,
  R1001_R00_RES_HIGH_ALL.

Unchanged carry-forward rows:
  R1000_REM16_R01,
  R1000_REM16_R02,
  R1000_REM16_R03,
  R1000_REM16_R04,
  R1000_REM16_R05,
  R1000_REM16_R06,
  R1000_REM16_R08,
  R1000_REM16_R09,
  R1000_REM16_R10,
  R1000_REM16_R11,
  R1000_REM16_R12,
  R1000_REM16_R13,
  R1000_REM16_R14,
  R1000_REM16_R15,
  R1001_REM16_R01,
  R1001_REM16_R02,
  R1001_REM16_R03,
  R1001_REM16_R04,
  R1001_REM16_R05,
  R1001_REM16_R06,
  R1001_REM16_R07,
  R1001_REM16_R08,
  R1001_REM16_R09,
  R1001_REM16_R10,
  R1001_REM16_R11,
  R1001_REM16_R12,
  R1001_REM16_R13,
  R1001_REM16_R14,
  R1001_REM16_R15.
```

The next 100x pass should not be a uniform suffix refinement.  The most useful
route is a local `k2,Delta4` prefix-boundary certificate or a small
2-to-3-rectangle staircase-prefix certificate, using `R1000_REM16_R00` and
`R1001_REM16_R00` as templates.  For high q3 rows, q2/q3/h4 splitting alone
has already failed at the tested granularity; include q5 tail splitting or a
direct Delta4 shape theorem before spending more grid budget.

### Tail Lower

Tail-lower residuals after split 4:

```text
1111:C_q1_unit_00 lower h residuals:
  C_q1_unit_00_q1L_q3L_q2L,
  C_q1_unit_00_q1H,
  C_q1_unit_00_q1L_q3H,
  C_q1_unit_00_q1L_q3L_q2H.

For promoted U5/U3 direction boxes:
  lower h portions below each certified tail start.

U5 q-residual:
  q3L_q2L_q1L_q5L_U5dir for qbits 0100,0101,0010,0011.

U3 q-residual:
  q3L_q2L_q1L_q5L_U3dir for qbits 1100,1101,1010,1011.
```

Active follow-up file:

```text
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_5.md
```

## BND_(2,4) Leaf Status

From the original leaf perspective, the task is not solved yet.

What is currently true:

```text
1. The pre-alpha mixed shells through the algebraic collar have local checksum
   closure in STATUS.md.
2. The current work has substantially reduced one first-SD14 transition-band
   obstruction: 0001 is closed, R2_low_HHHH is reduced to two smaller high-q
   residuals, 100x has moved from uniform row suffixes to row-block
   certificates, and tail-lower has more Hurwitz-empty tail rows.
3. The remaining blockers are still local residuals, not proof-level gaps in
   the final assembly text.
```

What remains before the leaf can be called solved:

```text
1. Close or emptily prune every residual listed above.
2. Run a deterministic overlap/checksum pass for the local transition-band
   partition.
3. Record the selected-leaf, vertex, strictness, alpha-boundary, and
   local-to-BND_(2,4) assembly bridge obligations.
4. Only after those ledgers pass can this local evidence be promoted toward a
   BND_(2,4) leaf closure statement.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Continue `000x` new residuals | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_4.md` | Close or shrink `R2_low_residual_hL/hH`, then the 15 `R3_A` labels. |
| 2 | Continue tail-lower directed split | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_5.md` | Start with `C_q1_unit_00_q1L_q3L_q2L`, then U5/U3 `q1L_q5L` strips. |
| 3 | Structural 100x prefix-boundary pass | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md` | Turn row-block observations into more prefix/staircase certificates or an exact local Delta4 shape certificate. |
| 4 | Local transition-band checksum | Computation Auditor | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Run after residuals are small enough for deterministic overlap accounting. |
| 5 | BND_(2,4) leaf assembly bridge | Sketcher/Source | `research_outputs/source_first_sd14_transition_positive_bridge_1.md` | Selected-leaf, four-vertex, strictness, alpha-boundary, and local-to-leaf obligations. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_7.md
