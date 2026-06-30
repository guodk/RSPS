# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 32 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_hardbox_isolation_1.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_14.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 32

```text
R2 boundary hardbox isolation:
  Split the hardest peel_3 child P11_q31_h41_q31_h41 into a 4-by-4 q3/h4 grid.
  All 16 children remained Hurwitz-positive but frequency-unclosed under
  b_7299, b_001, and b_0001.
  No selector-positive, Hurwitz-empty, or k2,Delta4-mixed child was produced.
  This confirms that uniform q3/h4 geometric isolation is no longer effective
  on that hard box.

Tail split 14:
  Continued the split-13 smallest lower-tail residual.
  Promoted 4 exact Hurwitz-empty tail rows and 0 positive selector boxes.
  Left 2 no-improvement rows.
  Six Hurwitz-positive lower prefixes were found but all still fail the
  staged b_7299 critical-slab frequency check.
```

## Current Local Residuals

### 000x R2 Boundary

The R2 boundary ledger is:

```text
6 strict selector-positive children have been promoted by peels 1 through 3.

Current residuals:
  4 frequency residuals from peel_2 outside the hard P11 core,
  14 frequency residuals from peel_3 inside the hard P11 core outside
    P11_q31_h41_q31_h41,
  16 frequency residuals from hardbox_isolation_1 replacing
    P11_q31_h41_q31_h41.
```

Route conclusion:

```text
Further uniform q3/h4 bisection is no longer the primary route for the hard
core.  The hard-box isolation produced 0/16 positives, and selector_lp_2 did
not find a finite-support feasible point.  The next R2 boundary step should
be a bounded rational LP/Farkas attempt on a declared support, or an analytic
active-row obstruction/retuning argument for the isolated hard-box family.
```

### 000x R2 Mixed

Unchanged from queue 32:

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

Unchanged from queue 32:

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  113 sixth-level residual boxes are carried.

HLLL:
  33 third-level residual boxes still unprocessed from batch 1.

HLLH:
  49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

### 100x

Unchanged from queue 32 while split_13 is pending:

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

Split 14 tightens the currently smallest tail-low chain.  The active smallest
unresolved residual is now:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,22151169/4294967296],
  q2=[49/32768,100353/67108864],
  q3=[33/32768,67585/67108864],
  q5=[33/32768,33793/33554432],
  h4=[11/2000,old_tail_start].
```

New split-14 lower-h portions below promoted tail starts remain open:

```text
q5H below
  1224481332377841660301353462519/193428131138340667952988160000000,
q5L_q1H below
  612242920953328574638671014103/96714065569170333976494080000000,
q5L_q1L_q3H below
  1224461992148102195903270866579/193428131138340667952988160000000,
q5L_q1L_q3L_q2H below
  1224465266583038283439975939753/193428131138340667952988160000000.
```

Carried unchanged:

```text
Lower h portions below the split-4 through split-13 promoted starts.
Other 1111:C_q1_unit_00 lower residuals.
U5/U3 q-residual strips.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The tail-low chain keeps
shrinking by exact empty-tail certificates.  However, the R2 boundary hard
box is now clearly the strongest qualitative blocker: both uniform geometric
isolation and simple/multi-parameter heuristic selector searches have failed
to produce a certificate.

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
| 1 | R2 boundary bounded LP/Farkas or active-row obstruction | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_farkas_1.md` | Work on the hardbox_isolation_1 support; uniform splitting is now low-yield. |
| 2 | R2 mixed residual continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md` | Continue from the 20 smaller mixed children and 3 frequency children left by closures 10-12. |
| 3 | R3_A LLLH sixth-level residual batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md` | Start processing the 113 carried LLLH sixth-level residual boxes. |
| 4 | R3_A HLLL/HLLH third-level residuals | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_hlll_batch_1.md` | Start or resume the 33 HLLL or 49 HLLH third-level residuals. |
| 5 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md` | Integrate the running split_13 if it returns. |
| 6 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_15.md` | Continue the q5-first/q1/q3/q2 pattern from split 14. |
| 7 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_33.md
