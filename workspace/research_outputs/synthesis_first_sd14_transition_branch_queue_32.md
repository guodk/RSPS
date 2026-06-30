# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 31 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_11.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 31

```text
R3_A batch 11:
  Processed the final three LLLH fifth-level residual boxes from the batch-4
  ledger.
  Replaced them by 48 sixth-level children:
    20 selector-positive,
    0 Hurwitz-empty,
    28 residual,
    0 frequency failures.
```

## Current Local Residuals

### 000x R2 Boundary

Unchanged from queue 31:

```text
6 strict selector-positive children have been promoted by peels 1 through 3.

Current residuals:
  4 frequency residuals from peel_2 outside the hard P11 core,
  15 frequency residuals from peel_3 inside the hard P11 core.

selector_lp_2 did not find a feasible selector on the declared 23040-row
support and did not produce a Farkas certificate.
```

### 000x R2 Mixed

Unchanged from queue 31:

```text
adopted R2 mixed positives: 21.

current residuals:
  3 frequency-unclosed Hurwitz-positive children from closure_10,
  20 k2,Delta4 mixed children from closures 10-12.

unexpanded closure-8 mixed parents:
  none.
```

Carried unchanged outside this local R2 boundary:

```text
R2_mid_1..R2_mid_4,
R2_top_1..R2_top_7,
R3_B1..R3_B4,
R3_C1..R3_C4.
```

### 000x R3_A

The LLLH fifth-level batch-4 queue is now exhausted.  The remaining R3_A
ledger is:

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  113 sixth-level residual boxes are carried:
    7 from batch 5,
    11 from batch 6,
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 from batch 10,
    28 from batch 11.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

Unchanged from queue 31 while split_13 is pending:

```text
local 100x certified positives: 120.

high-side mixed residual count:
  83 = 16 split-9 residuals
       + 2 split-10 residuals
       + 7 split-11 residuals
       + 6 split-12 residuals
       + 6 carried split-8 residuals
       + 9 carried split-7 residuals
       + 37 carried split-6 residuals.
```

### Tail Lower

Unchanged from queue 31 while split_14 is pending:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,11075585/2147483648],
  q2=[49/32768,50177/33554432],
  q3=[33/32768,33793/33554432],
  q5=[33/32768,16897/16777216],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  One subgoal improved: the
R3_A `LLLH` fifth-level queue is now fully processed.  The cost is a carried
set of 113 sixth-level `LLLH` residual boxes, so R3_A is not closed.  The
major qualitative blocker remains the R2 frequency-boundary hard core.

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
| 1 | R2 boundary hard-box support/Farkas or isolation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_3.md` | Focus on `P11_q31_h41_q31_h41`; either bounded rational LP/Farkas on a declared support or further isolate the single hard box. |
| 2 | R2 mixed residual continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md` | Continue from the 20 smaller mixed children and 3 frequency children left by closures 10-12. |
| 3 | R3_A LLLH sixth-level residual batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md` | Start processing the 113 carried LLLH sixth-level residual boxes. |
| 4 | R3_A HLLL/HLLH third-level residuals | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_hlll_batch_1.md` | Start or resume the 33 HLLL or 49 HLLH third-level residuals. |
| 5 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md` | Integrate the running split_13 if it returns. |
| 6 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_14.md` | Integrate the running split_14 if it returns. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_32.md
