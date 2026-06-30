# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 25 with:

```text
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_11.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_10.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 25

```text
Tail split 11:
  Continued the split-10 smallest lower-tail residual
    q5L_q1L_q3L_q2L.
  Promoted 4 exact Hurwitz-empty tail rows:
    q5H,
    q5L_q1H,
    q5L_q1L_q3H,
    q5L_q1L_q3L_q2H.
  Left 2 no-improvement tail rows:
    q5L,
    q5L_q1L_q3L_q2L.
  Promoted 0 positive selector boxes.
  Tested 6 Hurwitz-positive lower prefixes; the staged b_7299 row still
  failed at k2 on the critical slab, so these prefixes remain open.

R2 closure 10:
  Tested a q3/h4 split on three selected mixed parents:
    C_L_q3H_q3H_q3_02,
    M_L_q3H_q3H_q3_03,
    C_H_q1q2q3_101.
  Produced 6 positive children, 3 frequency-boundary children, and 3 mixed
  children.
  This is useful local evidence, but it is not adopted into the authoritative
  R2 residual ledger in this queue because it covers only 3 of the 11
  closure-8 mixed parents and would require expanding the R2 ledger explicitly.
```

## Current Local Residuals

### 000x R2

Authoritative R2 ledger remains queue-25 compatible:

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

Optional closure-10 replacement packet:

```text
If adopted later, closure_10 replaces three mixed parents
  C_L_q3H_q3H_q3_02,
  M_L_q3H_q3H_q3_03,
  C_H_q1q2q3_101
by 6 positive children plus 6 residual children
  (3 frequency-boundary, 3 mixed).
```

Carried unchanged outside this local R2 boundary:

```text
R2_mid_1..R2_mid_4,
R2_top_1..R2_top_7,
R3_B1..R3_B4,
R3_C1..R3_C4.
```

### 000x R3_A

Unchanged from queue 25:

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

Unchanged from queue 25:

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

Split 11 tightens the currently smallest tail-low chain.  The active smallest
unresolved residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,2768897/536870912],
  q2=[49/32768,12545/8388608],
  q3=[33/32768,8449/8388608],
  q5=[33/32768,4225/4194304],
  h4=[11/2000,old_tail_start].
```

New split-11 lower-h portions below promoted tail starts remain open:

```text
q5H below
  1224448492284769203427381529809/193428131138340667952988160000000,
q5L_q1H below
  612242289044832136692991087701/96714065569170333976494080000000,
q5L_q1L_q3H below
  61214689958498348134739856129/9671406556917033397649408000000,
q5L_q1L_q3L_q2H below
  9794559880600676038701964703/1547425049106725343623905280000.
```

Carried unchanged from split 10:

```text
Lower h portions below the four split-10 starts:
  q5H below 1224410960749829252714270749569/193428131138340667952988160000000,
  q5L_q1H below 244896626471923878526294408151/38685626227668133590597632000000,
  q5L_q1L_q3H below 1224101574520224771249101935111/193428131138340667952988160000000,
  q5L_q1L_q3L_q2H below 612076977952415506842845492899/96714065569170333976494080000000.

Lower h portions below all promoted starts in split 4 through split 9.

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

The original `BND_(2,4)` leaf remains unsolved.  The most recent step advanced
the tail-low chain with four exact empty-tail certificates, but no positive
selector prefix was promoted.  Open residuals remain in R2, R3_A, 100x, and
tail lower.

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
| 1 | R2 remaining boundary weak-domain certificate | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md` | Resolve or structurally classify the remaining R2 frequency-boundary corner; sampled directions point to the weak `b5=0` boundary. |
| 2 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_8.md` | Process more of the 12 remaining LLLH fifth-level residual boxes, or attack the 36 sixth-level residuals if a better shape split appears. |
| 3 | 100x non-all-high q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md` | Avoid the all-high child for now; try a lower-h carried residual, a carried split-7 residual, or a Delta4 threshold certificate. |
| 4 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_12.md` | Continue the q5-first/q1/q3/q2 pattern from split 11 on the new smallest residual. |
| 5 | R2 mixed high-corner continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_11.md` | Either adopt closure_10 and expand its six residual children, or process a disjoint subset of the remaining closure-8 mixed parents. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_26.md
