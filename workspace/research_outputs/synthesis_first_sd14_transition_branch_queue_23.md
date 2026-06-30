# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 22 with the following completed packets:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_8.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_5.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_9.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 22

```text
R2 closure 8:
  Replaced the four closure-7 residuals by 24 children.
  Promoted 12 positive children:
    9 by b_7299,
    3 by local selector b_001.
  Left 12 residual children:
    11 k2,Delta4 mixed,
    1 Hurwitz-positive but frequency-unclosed.
  New Hurwitz-empty children: 0.

R3_A batch 5:
  Processed the first three LLLH fifth-level residual boxes from batch 4.
  Split each once in q1,q2,q3,q5, giving 48 sixth-level children.
  Promoted 41 positive children.
  Left 7 k2,Delta4 mixed residuals.
  New Hurwitz-empty children: 0.

100x split 7:
  Processed one split-6 residual by a q5/h4 4-by-4 high-side staircase.
  Promoted 6 positive children.
  Left 10 k2,Delta4 mixed residuals inside that processed residual.
  The other 37 split-6 residuals are carried unchanged.

Tail lower split 9:
  Advanced the smallest q5L/q1L/q3L/q2L lower residual by q5, then q1, q3,
  and q2 splits.
  Promoted 4 exact k2,Delta4 empty tails.
  Promoted no positive box.
  Left a smaller low-low-low-low lower-h residual plus lower prefixes below
  the newly promoted tail starts.
```

## Current Local Residuals

### 000x R2

The R2 low monotone boundary ledger is now the 12 residuals in
`closure_8`.  Priority residuals:

```text
Hurwitz-positive but frequency-unclosed:
  C_H_q1q2q3_001
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[1384447/268435456,2768895/536870912],
    q2=[401407/268435456,802815/536870912],
    q3=[540671/536870912,33/32768],
    q5=[69631/67108864,17/16384],
    h4=[3941/625000,2017799/320000000].
    b_7299, b_001, b_1, and the recorded one-parameter b0 scan did not
    certify frequency positivity at depth 24.

q3-high mixed residuals:
  C_L_q3H_q3H_q3_02,
  C_L_q3H_q3H_q3_03,
  M_L_q3H_q3H_q3_03.

high-corner mixed residuals:
  C_H_q1q2q3_011,
  C_H_q1q2q3_101,
  C_H_q1q2q3_110,
  C_H_q1q2q3_111,
  M_H_q1q2q3_011,
  M_H_q1q2q3_101,
  M_H_q1q2q3_110,
  M_H_q1q2q3_111.
```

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
  18 fifth-level residual boxes from batch 4 remain unprocessed.
  7 new sixth-level residual boxes are listed in batch 5.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

```text
Certified positives total in this local 100x area:
  81 = 32 split-4 + 1 split-5 + 42 split-6 + 6 split-7.

Current q5/h4 high-side mixed residuals:
  47 = 10 new split-7 residuals + 37 carried split-6 residuals.

Carried unchanged:
  higher REM16 rows and lower structured residual remainders not targeted in
  split 6 or split 7.
```

### Tail Lower

The smallest local tail residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,692225/134217728],
  q2=[49/32768,3137/2097152],
  q3=[33/32768,2113/2097152],
  q5=[33/32768,1057/1048576],
  h4=[11/2000,old_tail_start].
```

Additional unresolved tail pieces:

```text
Lower h portions below the four split-9 starts:
  q5H below 1224335897679949351288049189089/193428131138340667952988160000000,
  q5L_q1H below 612240125236950394636571945779/96714065569170333976494080000000,
  q5L_q1L_q3H below 122371713479511154650840368027/19342813113834066795298816000000,
  q5L_q1L_q3L_q2H below 1223821887989952873230889661547/193428131138340667952988160000000.

Lower h portions below all earlier split-4 through split-8 promoted starts.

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

The original `BND_(2,4)` leaf remains unsolved.  The current turn has reduced
several local ledgers, but the leaf still has open residuals in R2, R3_A,
100x, and tail lower.  Leaf closure still requires:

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
| 1 | R2 frequency-unclosed child | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_child_1.md` | Resolve `C_H_q1q2q3_001` by a two-parameter selector perturbation, q3/h4 split near `u ~= 0.491`, or a replayable reason to subdivide. |
| 2 | R2 mixed high-corner continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_9.md` | Continue q3/high-corner splitting on the 11 `k2,Delta4` mixed residuals from closure 8. |
| 3 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_6.md` | Process more of the 18 remaining LLLH fifth-level residual boxes, or attack the 7 sixth-level residuals if shape suggests it. |
| 4 | 100x q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_8.md` | Continue the high-side q5/h4 staircase on the 10 split-7 residuals or move to the next carried split-6 residual. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_10.md` | Continue the q5-first tail split pattern on the new q5L/q1L/q3L/q2L residual. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_23.md
