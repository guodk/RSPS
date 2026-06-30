# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 29 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_10.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_13.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 29

```text
R2 boundary selector_lp_1:
  Tested one adjacent peel_3 hard-core frequency residual.
  Reducing b5 from 1/10000 down to 1/100000000 did not close it.
  b5=0 reintroduced the strict origin zero row.
  Coarse one-coordinate shifts around b_0001 did not close the tested child.
  This is a route diagnostic only, not a Farkas or infeasibility certificate.

R3_A batch 10:
  Processed the next three LLLH fifth-level residual boxes.
  Replaced them by 48 sixth-level children:
    36 selector-positive,
    0 Hurwitz-empty,
    12 residual,
    0 frequency failures.

Tail split 13:
  Continued the split-12 smallest lower-tail residual.
  Promoted 4 exact Hurwitz-empty tail rows and 0 positive selector boxes.
  Left 2 no-improvement rows.
  Six Hurwitz-positive lower prefixes were found but all still fail the
  staged b_7299 frequency check.
```

## Current Local Residuals

### 000x R2 Boundary

The original R2 frequency-boundary box has produced 6 strict
selector-positive children across peels 1 through 3.  The residual boundary
ledger remains:

```text
4 frequency residuals from peel_2 outside the hard P11 core.
15 frequency residuals from peel_3 inside the hard P11 core.
```

The selector_lp_1 single-child diagnostic did not close any residual.  Its
route conclusion is:

```text
Do not pursue b5-only or one-coordinate coarse tuning as the primary route.
The next selector route should use a genuine multi-parameter finite-support LP
or active-row solve on the peel_3 hard-core residuals.
```

The naive `b5=0` weak selector route remains blocked by:

```text
vertex=k2,
slab=[31/64,1/2],
index=(1,1,1,1,1,1,2),
lower =
  -138587680883416553506369833761/
   281474976710656000000000000000.
```

### 000x R2 Mixed

Unchanged from queue 29 while closure_12 is pending:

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

```text
LLLH:
  3 fifth-level residual boxes from batch 4 remain unprocessed.
  85 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 from batch 10.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

Unchanged from queue 29 while split_12 is pending:

```text
local 100x certified positives: 110.

high-side mixed residual count:
  78 = 16 split-9 residuals
       + 2 split-10 residuals
       + 7 split-11 residuals
       + 7 carried split-8 residuals
       + 9 carried split-7 residuals
       + 37 carried split-6 residuals.
```

### Tail Lower

Split 13 tightens the currently smallest tail-low chain.  The active smallest
unresolved residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,11075585/2147483648],
  q2=[49/32768,50177/33554432],
  q3=[33/32768,33793/33554432],
  q5=[33/32768,16897/16777216],
  h4=[11/2000,old_tail_start].
```

New split-13 lower-h portions below promoted tail starts remain open:

```text
q5H below
  1224476640935974166462214614989/193428131138340667952988160000000,
q5L_q1H below
  1224485659993605144414191746363/193428131138340667952988160000000,
q5L_q1L_q3H below
  1224437960476495237666049423109/193428131138340667952988160000000,
q5L_q1L_q3L_q2H below
  1224444509346367412739459569457/193428131138340667952988160000000.
```

Carried unchanged:

```text
Lower h portions below the split-4 through split-12 promoted starts.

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

The original `BND_(2,4)` leaf remains unsolved.  R3_A LLLH fifth-level
processing is close to finishing, and the tail-low chain keeps shrinking by
empty-tail certificates.  The main qualitative blocker remains the R2
boundary hard core, where simple selector tweaks and uniform q3/h4 splitting
are now low-yield.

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
| 1 | R2 boundary multi-parameter finite-support LP | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_2.md` | Build a declared finite support from the 15 peel_3 hard-core residuals and solve/attempt a rational multi-parameter retuning. |
| 2 | R2 mixed remaining high-corner parents | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_12.md` | Integrate the running closure_12 if it returns. |
| 3 | R3_A final LLLH fifth-level batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_11.md` | Process the remaining 3 LLLH fifth-level residual boxes from batch 4. |
| 4 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_12.md` | Integrate the running split_12 if it returns. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_14.md` | Continue the q5-first/q1/q3/q2 pattern from split 13. |
| 6 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_30.md
