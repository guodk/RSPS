# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 37 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_15.md
research_outputs/literature_three_vertex_bridge_bnd24_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_17_q5q2_ledger_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_1.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_17.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 37

R2 closure 15:

```text
The unique closure-14 R2 frequency residual remains open unconditionally.
Three-vertex replay passes exactly only when local k2 is omitted.
Local literature/source search found no theorem that permits omitting local k2.
Therefore closure 15 is diagnostic/conditional, not an adopted positive
certificate.
```

R2 closure 16/17:

```text
closure_16 was stopped: direction_probe/classify was too heavy and a repeated
process risk appeared.

closure_17_q5q2_ledger_1 is the bounded replacement:
65 closure-14 k2,Delta4 mixed residual parents
  -> 260 q5/q2 children
  -> 115 selector-positive children
  -> 0 Hurwitz-empty children
  -> 5 frequency residual children
  -> 140 k2,Delta4 mixed children
```

R3_A LLLH sixth-batch 3:

```text
18 sixth-level boxes -> 288 seventh-level children:
  162 positive,
  0 Hurwitz-empty,
  4 frequency residual,
  122 mixed residual.

The 4 frequency residuals were then split once in all q coordinates:
  4 seventh-level boxes -> 64 eighth-level children:
    60 positive,
    0 Hurwitz-empty,
    4 frequency residual,
    0 mixed residual.

Net for sixth-batch 3:
  222 positive,
  0 Hurwitz-empty,
  4 eighth-level frequency residual,
  122 seventh-level mixed residual.
```

100x:

```text
split_16:
  0 positives,
  16 mixed residuals.

split_17:
  2 positives,
  14 mixed residuals.

local 100x certified positives: 146.
high-side mixed residual count: 132.
frequency residuals: 0 in splits 16 and 17.
```

Tail lower:

```text
split_16 remains current:
  promoted empty tails: 4
  no-improvement rows: 2
  Hurwitz-positive lower prefixes: 6
  selector-prefix promotions: 0
  smallest active residual:
    q1=[169/32768,88604673/17179869184],
    q2=[49/32768,401409/268435456],
    q3=[33/32768,270337/268435456],
    q5=[33/32768,135169/134217728],
    h4=[11/2000,old_tail_start].
```

## Current Local Residuals

### 000x R2 Boundary

Closed at the current ledger granularity.

### 000x R2 Mixed

Unconditional ledger after closure 17:

```text
closure-14 selector positives: 88
closure-17 new selector positives from mixed branch: 115
adopted R2 mixed positives without three-vertex bridge: 203

current residuals:
  1 closure-14/15 frequency residual still open,
  5 q5/q2 frequency residual children from closure 17,
  140 q5/q2 k2,Delta4 mixed children from closure 17.
```

Conditional ledger if an external three-vertex theorem is later supplied and
verified with omitted special vertex equal to local `k2`:

```text
adopted R2 mixed positives: 204
current residuals:
  5 q5/q2 frequency residual children,
  140 q5/q2 k2,Delta4 mixed children.
```

The local file search does not justify using this conditional ledger as
unconditional.

### 000x R3_A

LLLH:

```text
0 fifth-level residual boxes remain unprocessed.
77 sixth-level residual boxes are still carried unchanged:
  9 from batch 8,
  28 from batch 9,
  12 from batch 10,
  28 from batch 11.

21 seventh-level mixed residual boxes from sixth-batch 1.
57 seventh-level mixed residual boxes from sixth-batch 2.
122 seventh-level mixed residual boxes from sixth-batch 3.
4 eighth-level frequency residual boxes from sixth-batch 3 frequency closure.
```

Other R3_A ledgers:

```text
HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.
179 unprocessed R3_A second-level boxes unchanged.
```

### 100x

```text
local 100x certified positives: 146.
high-side mixed residual count: 132.
frequency residuals: 0 in the recent split-14 through split-17 packets.
```

### Tail Lower

```text
smallest active residual:
  q1=[169/32768,88604673/17179869184],
  q2=[49/32768,401409/268435456],
  q3=[33/32768,270337/268435456],
  q5=[33/32768,135169/134217728],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The local first-SD14 transition-band subledger remains unsolved. The original
`BND_(2,4)` leaf is also not solved; outside this transition subledger,
`STATUS.md` still records strict alpha-exterior restart streams and other
non-terminal local lanes.

The strongest current pattern is stable across R2, R3, 100x, and tail:

```text
the hard residuals concentrate at local k2,
usually through k2,Delta4 mixed gates or k2 high-frequency slabs near u ~= 0.49.
```

The local three-vertex search did not convert this pattern into a theorem.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A LLLH sixth-batch 8 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_4.md` | Process the 9 remaining batch-8 sixth-level boxes; this is smaller than R2 and likely produces a clean finite ledger. |
| 2 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search a tailored selector or narrower frequency slab certificate for the four all-high `HHHH` residuals. |
| 3 | R2 closure-17 frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_closure_18.md` | Attack the 5 q5/q2 frequency residual children plus the closure-15 frequency residual with a four-vertex certificate; three-vertex replay remains non-adopted. |
| 4 | R2 closure-17 mixed residuals | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md` | Bounded direction probe on the 140 mixed residuals without frequency calls; choose split direction by k2,Delta4 only. |
| 5 | 100x escape from q5/h4 staircase | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid another mechanical split-7 q5/h4 replay unless a threshold or new selector reduces residual count. |
| 6 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only if a new selector/lift can certify a lower prefix; pure bisection has not promoted selector-positive prefixes. |
| 7 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after the transition-band queue is no longer the bottleneck. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_38.md
