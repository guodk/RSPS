# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 33 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_farkas_support_1.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 33

```text
R2 boundary hardbox active support:
  Audited the 16 children from hardbox_isolation_1.
  The most-negative failures are highly concentrated:
    all use index (1,1,1,1,1,1,5),
    and only three selector/slab patterns cover all 16 children.
  Pattern counts:
    6 rows: b_7299 on [4121995/8388608,8243991/16777216],
    5 rows: b_7299 on [8243991/16777216,1030499/2097152],
    5 rows: b_001  on [8244019/16777216,2061005/4194304].
```

This is not a Farkas certificate, but it sharply reduces the candidate support
for the next bounded LP/Farkas attempt.

## Current Local Residuals

### 000x R2 Boundary

The R2 boundary ledger is unchanged in coverage:

```text
6 strict selector-positive children have been promoted by peels 1 through 3.

Current residuals:
  4 frequency residuals from peel_2 outside the hard P11 core,
  14 frequency residuals from peel_3 inside the hard P11 core outside
    P11_q31_h41_q31_h41,
  16 frequency residuals from hardbox_isolation_1 replacing
    P11_q31_h41_q31_h41.
```

Route state:

```text
Uniform splitting and heuristic selector search are low-yield.
The next concrete task is now a bounded rational LP/Farkas attempt on the
three active hardbox support patterns, with selector-Hurwitz-side constraints.
```

### 000x R2 Mixed

Unchanged from queue 33:

```text
adopted R2 mixed positives: 21.

current residuals:
  3 frequency-unclosed Hurwitz-positive children from closure_10,
  20 k2,Delta4 mixed children from closures 10-12.

unexpanded closure-8 mixed parents:
  none.
```

### 000x R3_A

Unchanged from queue 33:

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

Unchanged from queue 33 while split_13 is pending:

```text
local 100x certified positives: 120.
high-side mixed residual count: 83.
```

### Tail Lower

Unchanged from queue 33 while split_15 is pending:

```text
q5L_q1L_q3L_q2L lower h residual:
  q1=[169/32768,22151169/4294967296],
  q2=[49/32768,100353/67108864],
  q3=[33/32768,67585/67108864],
  q5=[33/32768,33793/33554432],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The main progress in this
queue is strategic: the R2 boundary hardbox now has a small active support for
the next finite LP/Farkas attempt, rather than an amorphous failure over many
subboxes.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 boundary bounded LP/Farkas on active support | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_farkas_1.md` | Use the three active hardbox support patterns and add selector-Hurwitz-side bounds. |
| 2 | R2 mixed residual continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md` | Continue from the 20 smaller mixed children and 3 frequency children left by closures 10-12. |
| 3 | R3_A LLLH sixth-level residual batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md` | Start processing the 113 carried LLLH sixth-level residual boxes. |
| 4 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_13.md` | Integrate the running split_13 if it returns. |
| 5 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_15.md` | Integrate the running split_15 if it returns. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_34.md
