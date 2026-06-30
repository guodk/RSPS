# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 24 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_7.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_9.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 24

```text
R2 boundary selector slicing:
  Replaced the frequency-boundary residual from frequency_child_1 by
  6 positive selector-sliced boxes and one smaller upper-q3/upper-h4
  frequency-boundary residual.
  Selectors used locally: b_7299, b_001, b_0001.
  A direct sampled five-coefficient search again pushed toward b5 near zero;
  exact Bernstein checks did not close the remaining corner.

R3_A batch 7:
  Processed the next three LLLH fifth-level residuals.
  Promoted 30 positive sixth-level children.
  Left 18 k2,Delta4 mixed sixth-level residuals.
  New Hurwitz-empty children: 0.

100x split 9:
  Processed the all-high split-8 q5/h4 child S8_Q5_03_04_H4_03_04.
  Promoted 0 positive boxes and 0 Hurwitz-empty boxes.
  Replaced one mixed residual by 16 smaller mixed residuals.
  This is a negative route diagnostic for continuing all-high 4-by-4
  staircase splitting.
```

## Current Local Residuals

### 000x R2

Authoritative R2 ledger:

```text
Frequency-boundary residual after boundary_wspr_1:
  alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
  q1=[1384447/268435456,2768895/536870912],
  q2=[401407/268435456,802815/536870912],
  q3=[17301503/17179869184,33/32768],
  q5=[69631/67108864,17/16384],
  h4=[64569561/10240000000,2017799/320000000].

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
  12 fifth-level residual boxes from batch 4 remain unprocessed.
  36 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7.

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
  71 = 16 split-9 residuals + 9 carried split-8 residuals
       + 9 carried split-7 residuals + 37 carried split-6 residuals.

Route note:
  the all-high S8_Q5_03_04_H4_03_04 4-by-4 split produced no promotion.
  Prefer a lower-h carried residual or a threshold certificate before further
  all-high staircase splitting.
```

### Tail Lower

Unchanged from queue 24 until split_11 is integrated:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,1384449/268435456],
  q2=[49/32768,6273/4194304],
  q3=[33/32768,4225/4194304],
  q5=[33/32768,2113/2097152],
  h4=[11/2000,old_tail_start].
```

Other tail lower prefixes, carried U5/U3 strips, and the earlier split-4
through split-10 lower-h portions remain as in queue 24.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current round tightened
the most informative R2 boundary residual and advanced R3_A, but 100x
all-high splitting showed poor yield.  Open residuals remain in R2, R3_A,
100x, and tail lower.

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
| 1 | R2 remaining boundary weak-domain certificate | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md` | Resolve or structurally classify the remaining R2 frequency-boundary corner; the sampled direction points to the weak `b5=0` boundary. |
| 2 | R2 mixed high-corner continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_10.md` | Use q3/h4 or q1/q2/q3/h4 shape splits on the 11 mixed closure-8 residuals; q3-only splitting was low-yield. |
| 3 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_8.md` | Process more of the 12 remaining LLLH fifth-level residual boxes, or attack the 36 sixth-level residuals if a better shape split appears. |
| 4 | 100x non-all-high q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md` | Avoid the all-high child for now; try a lower-h split-8 residual, a carried split-7 residual, or a Delta4 threshold certificate. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_11.md` | Integrate the running split_11 if it returns; otherwise continue the q5-first pattern from queue 24. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_25.md
