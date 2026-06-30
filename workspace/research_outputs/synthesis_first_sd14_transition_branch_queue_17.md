# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 16 with four local computation packets:

- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_3.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_3.md`
- `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_5.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_7.md`

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 16

```text
R2 monotone boundary closure 3:
  The queue-16 HHHH residual was split once in q1,q2,q3,q5.
  Four disjoint staircase slabs cover all non-HHHH children:
    q1L;
    q1H q2L;
    q1H q2H q3L;
    q1H q2H q3H q5L.
  All four slabs pass all-vertex Hurwitz positivity and b_7299 frequency
  positivity with exact rows.
  The remaining R2 residual is the smaller HHHH child.
  A separate monotone h4 probe confirms that a terminal proof should use the
  algebraic k2,Delta4=0 threshold surface, not an unlimited q-only staircase.

R3_A batch 3:
  Processed the first three third-level residuals:
    LLLH/HHHL/HHHH,
    LLLH/HHHH/HHHL,
    LLLH/HHHH/HHHH.
  Split them once in all four q coordinates.
  Promoted 41 positive fourth-level children.
  No empty child and no frequency failure occurred.
  Seven fourth-level children remain as exact k2,Delta4 mixed blockers.

100x split 5:
  Processed higher REM16 rows with an 8-by-8 q2/q3 prefix probe.
  Promoted one positive box:
    P1000_REM16_R08_Q3_000_001_Q2_000_001.
  No Hurwitz-empty child was promoted.
  R1000_REM16_R08 is replaced by two mixed remainders.
  Zero-prefix blockers remain unresolved.

Tail lower split 7:
  Continued the smallest C_q1 lower residual from split 6.
  Promoted four improved k2,Delta4 Hurwitz-empty tail rows:
    q5H,
    q5L_q1H,
    q5L_q1L_q3H,
    q5L_q1L_q3L_q2H.
  No positive selector box was promoted.
  The low-low-low child remains at the imported old_tail_start lower residual.
```

## Current Local Residuals

### 000x

```text
R2 low monotone boundary:
  smaller HHHH child:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[43263/8388608,169/32768],
    q2=[12543/8388608,49/32768],
    q3=[8447/8388608,33/32768],
    q5=[8703/8388608,17/16384],
    h4=[3941/625000,2017799/320000000].
  Exact mixed rows:
    k2,Delta4 empty upper > 0 at idx (0,0,0,0,0,0,0);
    all-vertex Hurwitz-positive blocker < 0 at k2, idx (4,2,2,2,2,2,0).
  Next step should target the algebraic h4-threshold certificate for
  k2,Delta4=0 and use finite selector replay only on the D>0 side.

R3_A:
  Mixed-level queue after batch 3:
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
Certified positives:
  32 split-4 prefix/row-block positives,
  P1000_REM16_R08_Q3_000_001_Q2_000_001.

New mixed residuals replacing R1000_REM16_R08:
  R1000_REM16_R08_RES_LOWQ3_RIGHT,
  R1000_REM16_R08_RES_HIGHQ3_ALL.

Zero-prefix mixed blockers carried unchanged:
  R1000_R07_RES_LOW_RIGHT,
  R1000_R07_RES_HIGH_ALL,
  R1001_REM16_R07.

Higher rows carried after split 5:
  R1000_REM16_R09..R1000_REM16_R15,
  R1001_REM16_R08..R1001_REM16_R15.

Lower REM16 and structured residual remainders from split 4 not in split 5 are
carried unchanged.
```

### Tail Lower

```text
Smallest C_q1 branch after split 7:
  q5L_q1L_q3L_q2L lower h residual:
    q1=[169/32768,173057/33554432],
    q2=[49/32768,785/524288],
    q3=[33/32768,529/524288],
    q5=[33/32768,265/262144],
    h4=[11/2000,old_tail_start].

Lower h portions below the four newly promoted split-7 starts remain open:
  q5H below 1223885519260669942730719826209/193428131138340667952988160000000,
  q5L_q1H below 1224462949585218010972482876279/193428131138340667952988160000000,
  q5L_q1L_q3H below 152676312055554024758026768903/24178516392292583494123520000000,
  q5L_q1L_q3L_q2H below 244365899929885269360693191247/38685626227668133590597632000000.

Carried unchanged:
  lower h portions below split-4, split-5, and split-6 starts;
  other C_q1_unit_00 lower residuals;
  U5 q3L_q2L_q1L_q5L strips for 0100,0101,0010,0011;
  U3 q3L_q2L_q1L_q5L strips for 1100,1101,1010,1011.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  Queue 17 adds certified local
progress in all three active zones (`000x`, `100x`, and tail lower), but no
zone is closed.  Leaf closure still requires:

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
| 1 | R2 algebraic monotone-boundary certificate | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_threshold_1.md` | Use the h4-quadratic shape of k2,Delta4 and strict monotonicity to separate D<=0 as Hurwitz-empty; prove b_7299 positivity on the D>0 side by exact finite replay or an algebraic selector inequality. |
| 2 | Continue R3_A mixed-level batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md` | Process the seven LLLH fourth-level residuals or the next HLLL third-level residual block. |
| 3 | 100x shape route for mixed blockers | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md` | Use q5/h4 or local Delta4-shape splits on zero-prefix rows and the two new R08 remainders; avoid retrying the same coarse q2/q3 prefix. |
| 4 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_8.md` | Continue q5/q1/q3/q2 directed split in the new smallest C_q1 residual; seek a positive-selector lower box or a stronger shape route. |
| 5 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_17.md
