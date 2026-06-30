# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 26 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_finite_support_lp_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_11.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_8.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_12.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 26

```text
R2 boundary_wspr_2:
  The natural b5=0 weak-boundary candidate
    s^5+7520s^4+10010s^3+10010s^2+7299s
  is not a weak certificate on the closed residual.
  Exact 64-slab replay has a strictly negative k2 row:
    vertex=k2, slab=[31/64,1/2],
    index=(1,1,1,1,1,1,2),
    lower =
      -138587680883416553506369833761/
       281474976710656000000000000000.
  The u=0 zero rows and this interior k2 row coexist; increasing b5 alone
  repairs the origin but worsens the active k2 row.

R2 finite-support LP diagnostic:
  Collected 98048 nonzero 64-slab Bernstein linear inequalities with b5=0
  and leading coefficient fixed to 1.
  A projection search did not find a feasible weak selector candidate.
  Rounded/rationalized candidates still fail on the same k2,[31/64,1/2] row.
  This is route evidence only, not a Farkas certificate or infeasibility proof.

R2 mixed closure 11:
  Processed five closure-8 mixed parents disjoint from boundary_wspr_2.
  Split each once in q3 and h4.
  Produced 8 selector-positive children and 12 smaller k2,Delta4 mixed
  children.
  New Hurwitz-empty children: 0.

R3_A batch 8:
  Processed the next three LLLH fifth-level residual boxes.
  Replaced them by 48 sixth-level children:
    39 selector-positive,
    0 Hurwitz-empty,
    9 residual,
    0 frequency failures.

Tail split 12:
  Continued the split-11 smallest lower-tail residual.
  Promoted 4 exact Hurwitz-empty tail rows and 0 positive selector boxes.
  Left 2 no-improvement rows.
  Six Hurwitz-positive lower prefixes were found but all still fail the
  staged b_7299 frequency check.
```

## Current Local Residuals

### 000x R2 Boundary

The R2 frequency-boundary residual remains open:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q3=[17301503/17179869184,33/32768],
q5=[69631/67108864,17/16384],
h4=[64569561/10240000000,2017799/320000000].
```

Route conclusion:

```text
Do not treat b5=0 as a weak certificate for this closed box.
The active ledger is:
  zero rows at u=0 for all four vertices when b5=0,
  plus a negative k2 row near u ~= 0.491.
The next viable routes are:
  (a) a real rational LP/Farkas certificate on a declared finite support, or
  (b) q3/h4 peeling that carries the closed endpoint active-row ledger.
```

### 000x R2 Mixed

This queue adopts closure_10 and closure_11 as local replacements for the
processed closure-8 mixed parents.

Adopted positive promotions from R2 mixed processing:

```text
closure_10: 6 selector-positive children.
closure_11: 8 selector-positive children.
total newly adopted R2 mixed positives: 14.
```

Residuals replacing the three closure_10 parents:

```text
frequency-unclosed, Hurwitz-positive:
  C_L_q3H_q3H_q3_02 q3-low/h4-high,
  M_L_q3H_q3H_q3_03 q3-low/h4-high,
  C_H_q1q2q3_101 q3-low/h4-high.

k2,Delta4 mixed:
  C_L_q3H_q3H_q3_02 q3-high/h4-high,
  M_L_q3H_q3H_q3_03 q3-high/h4-high,
  C_H_q1q2q3_101 q3-high/h4-high.
```

Residuals replacing the five closure_11 parents:

```text
k2,Delta4 mixed:
  C_L_q3H_q3H_q3_03 q3-low/h4-high,
  C_L_q3H_q3H_q3_03 q3-high/h4-high,
  C_H_q1q2q3_011 q3-low/h4-high,
  C_H_q1q2q3_011 q3-high/h4-low,
  C_H_q1q2q3_011 q3-high/h4-high,
  C_H_q1q2q3_110 q3-high/h4-high,
  C_H_q1q2q3_111 q3-low/h4-low,
  C_H_q1q2q3_111 q3-low/h4-high,
  C_H_q1q2q3_111 q3-high/h4-low,
  C_H_q1q2q3_111 q3-high/h4-high,
  M_H_q1q2q3_011 q3-low/h4-high,
  M_H_q1q2q3_011 q3-high/h4-high.
```

Unexpanded closure-8 mixed parents still carried:

```text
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
  9 fifth-level residual boxes from batch 4 remain unprocessed.
  45 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

Unchanged from queue 26 while split_10 is pending:

```text
Certified positives total in this local 100x area:
  87 = 32 split-4 + 1 split-5 + 42 split-6 + 6 split-7 + 6 split-8.

Current q5/h4 high-side mixed residuals:
  71 = 16 split-9 residuals + 9 carried split-8 residuals
       + 9 carried split-7 residuals + 37 carried split-6 residuals.
```

### Tail Lower

Split 12 tightens the currently smallest tail-low chain.  The active smallest
unresolved residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,5537793/1073741824],
  q2=[49/32768,25089/16777216],
  q3=[33/32768,16897/16777216],
  q5=[33/32768,8449/8388608],
  h4=[11/2000,old_tail_start].
```

New split-12 lower-h portions below promoted tail starts remain open:

```text
q5H below
  1224467258052239178783936919929/193428131138340667952988160000000,
q5L_q1H below
  1224485296167501134687891182677/193428131138340667952988160000000,
q5L_q1L_q3H below
  612194953353826239671149328133/96714065569170333976494080000000,
q5L_q1L_q3L_q2H below
  612201502223698414744559474481/96714065569170333976494080000000.
```

Carried unchanged:

```text
Lower h portions below the split-4 through split-11 promoted starts.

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

The original `BND_(2,4)` leaf remains unsolved.  The current round made real
local progress in R2 mixed, R3_A, and the tail-low chain, and it also ruled
out the naive closed-box `b5=0` weak selector route for the R2 boundary
residual.  Open residuals remain in R2 boundary, R2 mixed, R3_A, 100x, and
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
| 1 | R2 boundary q3/h4 peeling or finite-support Farkas | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_1.md` | Because the naive b5=0 weak selector failed, either peel the closed upper q3/h4 corner or produce a real rational LP/Farkas certificate for a declared support. |
| 2 | R2 mixed remaining high-corner parents | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_12.md` | Process `M_H_q1q2q3_101`, `M_H_q1q2q3_110`, `M_H_q1q2q3_111`, or continue the high-h4 residuals from closure_10/11. |
| 3 | R3_A next LLLH batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_9.md` | Process the next three of the 9 remaining LLLH fifth-level residual boxes. |
| 4 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_13.md` | Continue the q5-first/q1/q3/q2 pattern from split 12 on the new smallest residual. |
| 5 | 100x non-all-high q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md` | Integrate the pending split_10 if it returns; otherwise continue with a non-all-high carried residual. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_27.md
