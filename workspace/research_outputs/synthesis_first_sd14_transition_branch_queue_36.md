# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 35 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_13.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 35

R2 mixed closure 13:

```text
closure-10 frequency residuals promoted: 3
mixed parents processed: 20
q3/h4 children checked from mixed parents: 80
new selector-positive children from mixed parents: 30
new Hurwitz-empty children: 0
new frequency residual children: 0
new k2,Delta4 mixed residual children: 50
```

The R2-boundary selector also closes the three closure-10 frequency residuals.
A second local selector

```text
r2_mixed_d_1_50000 =
  s^5 + 9399837/1250 s^4 + 50049899/5000 s^3
  + 50050499/5000 s^2 + 364948701/50000 s
  + 450991/5000000
```

closes the only frequency child that appears during the 80-child scan.

## Current Local Residuals

### 000x R2 Boundary

Closed at the current ledger granularity.

```text
strict selector positives from peels 1-3: 6
new selector positives from selector_closure_1: 34
remaining R2 boundary frequency residuals: 0
```

### 000x R2 Mixed

Updated by closure 13:

```text
adopted R2 mixed positives: 54.

current residuals:
  0 frequency-unclosed Hurwitz-positive children,
  50 k2,Delta4 mixed children.
```

The remaining R2 mixed obstruction is now a pure `k2,Delta4` high-corner
chain.  Further frequency-selector work is not the primary blocker for this
ledger.

### 000x R3_A

Unchanged from queue 35:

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

Unchanged from queue 35:

```text
local 100x certified positives: 124.
high-side mixed residual count: 94.
```

### Tail Lower

Unchanged from queue 35:

```text
smallest active residual:
  q1=[169/32768,44302337/8589934592],
  q2=[49/32768,200705/134217728],
  q3=[33/32768,135169/134217728],
  q5=[33/32768,67585/67108864],
  h4=[11/2000,old_tail_start].
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The 000x R2 frequency
obstructions have been removed:

```text
R2 boundary frequency residuals: closed.
R2 mixed frequency residuals: closed.
```

The leading unresolved mass is now:

```text
1. R2 mixed pure k2,Delta4 high-corner chain,
2. R3_A residual ledger,
3. 100x high-side mixed ledger,
4. tail-lower chain.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 mixed Delta4 high-corner continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md` | Work on the 50 smaller `k2,Delta4` mixed boxes. Prefer Delta4 threshold/monotonicity or targeted high-corner splitting. |
| 2 | R3_A LLLH sixth-level residual batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_1.md` | Start processing the 113 carried LLLH sixth-level residual boxes. |
| 3 | 100x non-all-high continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_14.md` | Continue a lower-h carried split-8 or split-7 residual before returning to the split-9 all-high block. |
| 4 | Tail smallest low-low residual | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_16.md` | Continue the split-15 smallest residual, or try selector retuning for the Hurwitz-positive lower prefixes. |
| 5 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_36.md
