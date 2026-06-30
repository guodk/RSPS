# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 23 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_child_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_9.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_6.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_10.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 23

```text
R2 frequency child 1:
  Replaced the Hurwitz-positive/frequency-unclosed child C_H_q1q2q3_001 by
  18 positive subboxes and one smaller upper-q3/upper-h4 boundary residual.
  The repeated blocker is pinned to the closed upper q3/h4 boundary point.

R2 closure 9 diagnostic:
  A q3-only diagnostic on the 11 mixed closure-8 residuals gave only
  2 positive, 4 Hurwitz-positive/frequency-unclosed, and 16 mixed children.
  It is not adopted as the authoritative R2 ledger.

R3_A batch 6:
  Processed the next three LLLH fifth-level residuals.
  Promoted 37 positive children.
  Left 11 k2,Delta4 mixed sixth-level residuals.
  New Hurwitz-empty children: 0.

100x split 8:
  Processed split-7 residual S7_Q5_03_04_H4_01_02.
  Promoted 6 positive q5/h4 children.
  Left 10 k2,Delta4 mixed residuals.
  New Hurwitz-empty children: 0.

Tail lower split 10:
  Continued the q5-first low-low-low-low tail pattern.
  Promoted 4 exact k2,Delta4 empty tails.
  Promoted no positive boxes.
  Left a smaller q5L/q1L/q3L/q2L lower-h residual.
```

## Current Local Residuals

### 000x R2

Authoritative R2 ledger:

```text
Frequency-boundary residual from frequency_child_1:
  alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
  q1=[1384447/268435456,2768895/536870912],
  q2=[401407/268435456,802815/536870912],
  q3=[4325375/4294967296,33/32768],
  q5=[69631/67108864,17/16384],
  h4=[3228477/512000000,2017799/320000000].

Mixed k2,Delta4 residuals from closure_8:
  C_L_q3H_q3H_q3_02,
  C_L_q3H_q3H_q3_03,
  M_L_q3H_q3H_q3_03,
  C_H_q1q2q3_011,
  C_H_q1q2q3_101,
  C_H_q1q2q3_110,
  C_H_q1q2q3_111,
  M_H_q1q2q3_011,
  M_H_q1q2q3_101,
  M_H_q1q2q3_110,
  M_H_q1q2q3_111.
```

The q3-only closure-9 diagnostic is useful for route selection but does not
replace this ledger.

Carried unchanged outside this local R2 boundary:

```text
R2_mid_1..R2_mid_4,
R2_top_1..R2_top_7,
R3_B1..R3_B4,
R3_C1..R3_C4.
```

### 000x R3_A

```text
LLLH:
  15 fifth-level residual boxes from batch 4 remain unprocessed.
  18 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

```text
Certified positives total in this local 100x area:
  87 = 32 split-4 + 1 split-5 + 42 split-6 + 6 split-7 + 6 split-8.

Current q5/h4 high-side mixed residuals:
  56 = 10 new split-8 residuals + 9 carried split-7 residuals
       + 37 carried split-6 residuals.

Carried unchanged:
  higher REM16 rows and lower structured residual remainders not targeted in
  split 6, split 7, or split 8.
```

### Tail Lower

The smallest local tail residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,1384449/268435456],
  q2=[49/32768,6273/4194304],
  q3=[33/32768,4225/4194304],
  q5=[33/32768,2113/2097152],
  h4=[11/2000,old_tail_start].
```

Additional unresolved tail pieces:

```text
Lower h portions below the four split-10 starts:
  q5H below 1224410960749829252714270749569/193428131138340667952988160000000,
  q5L_q1H below 244896626471923878526294408151/38685626227668133590597632000000,
  q5L_q1L_q3H below 1224101574520224771249101935111/193428131138340667952988160000000,
  q5L_q1L_q3L_q2H below 612076977952415506842845492899/96714065569170333976494080000000.

Lower h portions below all earlier split-4 through split-9 promoted starts.

Other 1111:C_q1_unit_00 lower residuals:
  C_q1_unit_00_q1H,
  C_q1_unit_00_q1L_q3H,
  C_q1_unit_00_q1L_q3L_q2H.

U5 q-residual:
  q3L_q2L_q1L_q5L_U5dir for qbits 0100,0101,0010,0011.

U3 q-residual:
  q3L_q2L_q1L_q5L_U3dir for qbits 1100,1101,1010,1011.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current round reduced
the R2 frequency child, the R3_A LLLH queue, one 100x high-side residual, and
the smallest tail-lower residual.  Open residuals remain in R2, R3_A, 100x,
and tail lower.

Leaf closure still requires:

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
| 1 | R2 upper-boundary WSPR/selector point | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_1.md` | Resolve the remaining frequency-boundary residual from `frequency_child_1` using a weak-SPR/common-domain certificate, exact two-parameter selector search, or boundary-active bookkeeping plus nearby open-box cover. |
| 2 | R2 mixed high-corner continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_10.md` | Use q3/h4 or q1/q2/q3/h4 shape splits on the 11 mixed closure-8 residuals; q3-only splitting was low-yield. |
| 3 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_7.md` | Process more of the 15 remaining LLLH fifth-level residual boxes, or attack the 18 sixth-level residuals if a better shape split appears. |
| 4 | 100x q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md` | Continue the high-side q5/h4 staircase on the 10 split-8 residuals or another carried split-7 residual. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_11.md` | Continue the q5-first tail split pattern on the new q5L/q1L/q3L/q2L residual. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_24.md
