# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 38 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_4.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_closure_18.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_18.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 38

R3_A LLLH sixth-batch 4:

```text
9 sixth-level boxes from the batch-8 carry -> 144 seventh-level children:
  103 positive,
  0 Hurwitz-empty,
  0 frequency residual,
  41 mixed residual.
```

R2 frequency residual closure 18:

```text
6 current R2 frequency residual parents checked:
  0 selector-positive,
  6 frequency residual,
  0 Hurwitz-empty,
  0 Hurwitz-mixed.

Every one-dimensional split q1/q2/q3/q5/h4 gives:
  6 selector-positive children,
  6 frequency residual children.

The tested two-dimensional splits q2_q5, q2_q3, q3_q5, q1_q2, q2_h4, q3_h4
all give:
  18 selector-positive children,
  6 frequency residual children.
```

Thus the six R2 frequency residuals are not closed by the current four-vertex
selector list plus one- or two-coordinate bisection. The blockers remain local
`k2` high-frequency `hatF` slabs near `u ~= 0.491`.

R2 mixed q5/q2 direction probe 18:

```text
140 closure-17 mixed residual rows parsed.
First shard of 20 residuals probed with Hurwitz-only q1/q2/q3/q5/h4 bisection:
  q1: 19 positive, 0 empty, 21 mixed
  q2: 18 positive, 0 empty, 22 mixed
  q3:  8 positive, 0 empty, 32 mixed
  q5:  9 positive, 0 empty, 31 mixed
  h4: 12 positive, 0 empty, 28 mixed
```

This is shard evidence only, but it gives a clear local direction signal:
continue the R2 mixed lane by q1 first, not by another q5/q2 replay.

## Current Local Residuals

### 000x R2 Frequency

Unchanged in count:

```text
1 closure-14/15 frequency residual,
5 closure-17 q5/q2 frequency residual children.
```

All six remain open unconditionally. The earlier three-vertex replay remains
conditional only because no local source theorem was found that permits
omitting the observed special vertex.

### 000x R2 Mixed

Unconditional ledger after closure 17 remains:

```text
closure-14 selector positives: 88
closure-17 new selector positives from mixed branch: 115
adopted R2 mixed positives without three-vertex bridge: 203

current residuals:
  6 frequency residuals as above,
  140 q5/q2 k2,Delta4 mixed children.
```

The first 20 of the 140 mixed children have a q1-first Hurwitz direction
signal, but this has not yet been converted into a full selector-positive
closure packet.

### 000x R3_A

LLLH after sixth-batch 4:

```text
0 fifth-level residual boxes remain unprocessed.
68 sixth-level residual boxes remain unchanged:
  28 from batch 9,
  12 from batch 10,
  28 from batch 11.

seventh-level mixed residual boxes carried:
  21 from sixth-batch 1,
  57 from sixth-batch 2,
  122 from sixth-batch 3,
  41 from sixth-batch 4.

4 eighth-level frequency residual boxes remain from sixth-batch 3 frequency
closure.
```

Other R3_A ledgers are unchanged:

```text
HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.
179 unprocessed R3_A second-level boxes unchanged.
```

### 100x

Unchanged from queue 38:

```text
local 100x certified positives: 146.
high-side mixed residual count: 132.
frequency residuals: 0 in recent split-14 through split-17 packets.
```

### Tail Lower

Unchanged from queue 38:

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
`BND_(2,4)` leaf remains unsolved. No terminal proof, counterexample, or
no-common-`P^5` obstruction has been established.

The strongest current bottleneck pattern remains:

```text
local k2 is the active hard vertex,
through either k2,Delta4 mixed gates or k2 high-frequency hatF slabs near
u ~= 0.491.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A LLLH sixth-batch 9 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5.md` | Process the 28 remaining batch-9 sixth-level boxes; this continues the cleanest finite ledger after batch 8 was exhausted. |
| 2 | R2 mixed q1 shard closure | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md` | Convert the first 20 closure-17 mixed residuals' q1 Hurwitz-positive children into full selector-positive/frequency/mixed ledger. |
| 3 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search a tailored selector or narrower frequency slab certificate for the four all-high residuals. |
| 4 | R2 frequency residuals | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_selector_search_19.md` | Existing four-vertex selectors and one/two-coordinate splits do not close them; next work needs a new selector or weak-SPR-domain argument. |
| 5 | R2 mixed remaining shards | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_probe_19.md` | Extend the q1 direction probe over the remaining 120 mixed residuals in small shards before committing to a full split. |
| 6 | 100x escape from q5/h4 staircase | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless a threshold or selector reduces residual count. |
| 7 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only if a new selector/lift can certify a lower prefix. |
| 8 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after the transition-band queue is no longer the bottleneck. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_39.md
