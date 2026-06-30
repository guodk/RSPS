# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 27 with:

```text
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_10.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 27

```text
100x split 10:
  Processed the non-all-high carried split-8 residual
    S8_Q5_02_03_H4_01_02.
  Split it into 16 q5/h4 children.
  Promoted 14 selector-positive children, using accepted selectors
    b_7299, b_001, b_0001.
  Left 2 k2,Delta4 mixed residual children.
  New Hurwitz-empty children: 0.
```

This confirms the route note from queue 25: avoiding the all-high staircase is
currently much higher yield in the 100x block.

## Current Local Residuals

### 000x R2 Boundary

Unchanged from queue 27.  The R2 frequency-boundary residual remains open:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q3=[17301503/17179869184,33/32768],
q5=[69631/67108864,17/16384],
h4=[64569561/10240000000,2017799/320000000].
```

The naive `b5=0` weak selector route is blocked by the exact active row:

```text
vertex=k2,
slab=[31/64,1/2],
index=(1,1,1,1,1,1,2),
lower =
  -138587680883416553506369833761/
   281474976710656000000000000000.
```

### 000x R2 Mixed

Unchanged from queue 27:

```text
closure_10 + closure_11 adopted positives: 14.

closure_10 residuals:
  3 frequency-unclosed Hurwitz-positive children,
  3 k2,Delta4 mixed children.

closure_11 residuals:
  12 k2,Delta4 mixed children.

unexpanded closure-8 mixed parents:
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

Unchanged from queue 27:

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

The local 100x certified-positive count is now:

```text
101 = 32 split-4 + 1 split-5 + 42 split-6
      + 6 split-7 + 6 split-8 + 14 split-10.
```

The high-side mixed residual count is now:

```text
72 = 16 split-9 residuals
     + 2 new split-10 residuals
     + 8 carried split-8 residuals
     + 9 carried split-7 residuals
     + 37 carried split-6 residuals.
```

The two new split-10 residuals are:

```text
S10_Q5_02_03_H4_03_04:
  q5=[4125/4194304,8251/8388608],
  h4=[8019509/1280000000,1002481/160000000].

S10_Q5_03_04_H4_03_04:
  q5=[8251/8388608,2063/2097152],
  h4=[8019509/1280000000,1002481/160000000].
```

All other coordinates are inherited from the processed parent:

```text
q1=[1356/262144,85/16384],
q2=[12509/8388608,49/32768],
q3=[67269/67108864,269111/268435456].
```

Route note:

```text
Continue lower-h carried split-8/split-7 residuals before returning to the
all-high split-9 block.  Inside the processed split-10 parent, only h4-high
children remain mixed.
```

### Tail Lower

Unchanged from queue 27.  The active smallest unresolved residual is:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,5537793/1073741824],
  q2=[49/32768,25089/16777216],
  q3=[33/32768,16897/16777216],
  q5=[33/32768,8449/8388608],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The newest 100x packet gives
good local progress and validates the non-all-high strategy, but open
residuals remain in R2 boundary, R2 mixed, R3_A, 100x, and tail lower.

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
| 4 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_11.md` | Continue another lower-h carried split-8/split-7 residual; the split-10 route had 14/16 yield. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_13.md` | Continue the q5-first/q1/q3/q2 pattern from split 12 on the new smallest residual. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_28.md
