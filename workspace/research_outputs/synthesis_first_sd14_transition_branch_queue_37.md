# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 36 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_split_direction_probe_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_closure_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_15.md
research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 36

R2 mixed direction probe:

```text
50 closure-13 residuals, one extra bisection per coordinate on k2,Delta4:
q1: 22 k2-positive, 0 k2-empty, 78 mixed.
q2: 32 k2-positive, 0 k2-empty, 68 mixed.
q3:  7 k2-positive, 0 k2-empty, 93 mixed.
q5: 35 k2-positive, 0 k2-empty, 65 mixed.
h4: 14 k2-positive, 0 k2-empty, 86 mixed.
```

R2 mixed closure 14:

```text
50 mixed parents split once in q5 -> 100 children.
34 selector-positive children.
0 Hurwitz-empty children.
1 Hurwitz-positive frequency residual.
65 k2,Delta4 mixed residuals.
```

The unique R2 frequency residual was depth-probed through 32 with the current
selector set and did not close.  A one-step split probe closes only the low-side
half in each of `q1,q2,q3,q5,h4`; the high-side half remains frequency-open.

R3_A LLLH sixth-batch 1:

```text
7 sixth-level boxes -> 112 seventh-level children:
91 positive, 0 Hurwitz-empty, 0 frequency residual, 21 mixed residual.
```

R3_A LLLH sixth-batch 2 plus frequency closures:

```text
11 sixth-level boxes -> initial 176 seventh-level children:
116 positive, 0 Hurwitz-empty, 3 frequency residual, 57 mixed residual.

The 3 frequency residuals were split -> 45 positives + 3 frequency residuals,
then the remaining 3 eighth-level frequency residuals were certified by b_001.

Net for batch 2:
161 positive, 0 Hurwitz-empty, 0 frequency residual, 57 mixed residual.
```

100x:

```text
split_14: 16 children, 12 positives, 0 empty, 4 mixed.
split_15: 16 children, 8 positives, 0 empty, 8 mixed, 0 frequency.
local 100x positives: 144.
high-side mixed residual count: 104.
```

Tail lower:

```text
split_16 promoted empty tails: 4
no-improvement rows: 2
Hurwitz-positive lower prefixes: 6
selector-prefix promotions: 0
new smallest active residual:
  q1=[169/32768,88604673/17179869184],
  q2=[49/32768,401409/268435456],
  q3=[33/32768,270337/268435456],
  q5=[33/32768,135169/134217728],
  h4=[11/2000,old_tail_start].
```

## Current Local Residuals

### 000x R2 Boundary

Closed at the current ledger granularity.

```text
strict selector positives from peels 1-3: 6
new selector positives from selector_closure_1: 34
remaining R2 boundary frequency residuals: 0
```

### 000x R2 Mixed

Updated by closure 14:

```text
adopted R2 mixed positives: 88
current residuals:
  1 Hurwitz-positive frequency residual,
  65 k2,Delta4 mixed residuals.
```

The immediate R2 blocker is no longer broad frequency failure; it is one narrow
high-side frequency residual plus a larger pure mixed `k2,Delta4` ledger.

### 000x R3_A

LLLH progress:

```text
0 fifth-level residual boxes remain unprocessed.
95 sixth-level residual boxes are still carried unchanged:
  18 from batch 7,
  9 from batch 8,
  28 from batch 9,
  12 from batch 10,
  28 from batch 11.

21 seventh-level mixed residual boxes from sixth-batch 1.
57 seventh-level mixed residual boxes from sixth-batch 2.
0 frequency residuals from sixth-batches 1-2.
```

Other R3_A ledgers remain:

```text
HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.
179 unprocessed R3_A second-level boxes unchanged.
```

### 100x

Updated through split 15:

```text
local 100x certified positives: 144.
high-side mixed residual count: 104.
frequency residuals: 0 in split_14 and split_15.
```

### Tail Lower

Updated through split 16:

```text
smallest active residual:
  q1=[169/32768,88604673/17179869184],
  q2=[49/32768,401409/268435456],
  q3=[33/32768,270337/268435456],
  q5=[33/32768,135169/134217728],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The strongest progress since
queue 36 is:

```text
1. R2 boundary remains closed.
2. R2 mixed gained 34 new positives but now has one narrow frequency residual.
3. R3_A LLLH processed 18 sixth-level boxes total in two packets:
   252 net positives and 78 net mixed residuals, with frequency residuals
   closed for those packets.
4. 100x gained 20 new positives across splits 14 and 15.
5. tail split_16 promoted 4 more empty tails.
```

The leading unresolved mass is:

```text
1. R2 mixed: 1 narrow frequency residual + 65 k2,Delta4 mixed residuals.
2. R3_A: 95 LLLH sixth-level boxes, 78 LLLH seventh-level mixed boxes,
   HLLL/HLLH ledgers, and 179 second-level boxes.
3. 100x: 104 high-side mixed residuals.
4. tail-lower chain: all-low smallest residual and lower portions below
   split-16 tail starts.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 mixed unique frequency residual | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_15.md` | Either local selector retuning near `u ~= 0.491`, or a staged high-side staircase that closes the residual without uncontrolled growth. |
| 2 | R2 mixed q5/q2 continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_16.md` | Work on the 65 k2,Delta4 mixed boxes. Direction probe suggests q2 or q5 are higher-yield than h4/q3. |
| 3 | R3_A LLLH sixth-batch 3 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3.md` | Continue the 18 sixth-level boxes from residual batch 7, following the batch-1/batch-2 pattern. |
| 4 | 100x lower-side split-7 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_16.md` | Continue another remaining lower-side split-7 residual before returning to split-9 all-high. |
| 5 | Tail smallest all-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue split_16 smallest residual or test selector retuning for lower prefixes. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_37.md
