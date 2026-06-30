# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 39 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md
research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_5_hurwitz_probe_1.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 39

R2 mixed q1 shard closure 19:

```text
first 20 closure-17 mixed residuals -> 40 q1 children:
  18 selector-positive,
  1 frequency residual,
  0 Hurwitz-empty,
  21 k2,Delta4 mixed.
```

R2 mixed q1 shard closure 20:

```text
second 20 closure-17 mixed residuals -> 40 q1 children:
  9 selector-positive,
  0 frequency residual,
  0 Hurwitz-empty,
  31 k2,Delta4 mixed.
```

Thus q1 is useful on the first shard but weak on the second shard. A full q1
mechanical replay is not currently justified.

R3_A LLLH batch9 Hurwitz probe:

```text
first 7 of 28 batch-9 sixth-level residual boxes -> 112 seventh-level children:
  66 Hurwitz-positive,
  0 Hurwitz-empty,
  46 k2,Delta4 mixed.
```

The attempted full selector replay for this shard was stopped because it did
not complete the first parent quickly. The Hurwitz-only probe shows two
different sublanes:

```text
parents 1-3: mostly Hurwitz-positive, suitable for a frequency replay lane;
parents 4-7: mixed-heavy, suitable for a Hurwitz direction-split lane.
```

## Current Local Residuals

### 000x R2 Frequency

Still open unconditionally:

```text
6 frequency residuals from closure 18,
plus 1 new q1-shard frequency residual from closure 19.
```

### 000x R2 Mixed

After adopting closures 19 and 20 locally:

```text
closure-17 mixed residual rows processed by q1 shard closures: 40 of 140.

new selector-positive children from closure 19/20: 27.
new residual children from closure 19/20: 53
  1 frequency residual,
  52 k2,Delta4 mixed.

unprocessed closure-17 mixed residual rows: 100.
```

This increases the residual child count inside the processed shards, so it is
not a closure strategy by itself. It is a finite positive-certificate
extraction plus a diagnostic.

### 000x R3_A

LLLH after queue 39 and the new Hurwitz probe:

```text
68 sixth-level residual boxes remained after sixth-batch 4:
  28 from batch 9,
  12 from batch 10,
  28 from batch 11.

Batch9 first seven were Hurwitz-probed only:
  66 Hurwitz-positive children await frequency replay;
  46 Hurwitz-mixed children need direction splitting;
  the original seven sixth-level boxes are not replaced by a full closure packet.
```

Other R3_A ledgers are unchanged:

```text
21 seventh-level mixed residuals from sixth-batch 1.
57 seventh-level mixed residuals from sixth-batch 2.
122 seventh-level mixed residuals from sixth-batch 3.
41 seventh-level mixed residuals from sixth-batch 4.
4 eighth-level frequency residuals from sixth-batch 3 frequency closure.
HLLL: 33 third-level residual boxes.
HLLH: 49 third-level residual boxes.
179 unprocessed R3_A second-level boxes.
```

### 100x And Tail Lower

Unchanged from queue 39.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved. No terminal proof,
counterexample, or no-common-`P^5` obstruction has been established.

The current finite-ledger work has narrowed the local bottleneck:

```text
R2: q1 extraction gives positives but grows mixed/frequency residuals.
R3 batch9: split into Hurwitz-positive frequency-replay sublane and
           Hurwitz-mixed direction-split sublane.
WSPR-region-first: source-backed and aligned with expert advice, but a
                   computational common-WSPR oracle still needs optimization.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A batch9 frequency replay micro-shard | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_1.md` | Replay compactified frequency only for the 66 Hurwitz-positive children from the first seven batch9 parents, in smaller chunks with progress. |
| 2 | R3_A batch9 mixed direction probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_1.md` | For the 46 mixed children from the first seven parents, probe q1/q2/q3/q5 directions using Hurwitz-only checks. |
| 3 | R2 mixed direction probe for rows 21-40 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_19.md` | Since q1 was weak on shard 2, compare directions before any further split. |
| 4 | R2 frequency residual selector/WSPR route | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_wspr_oracle_19.md` | Need optimized common-WSPR or new selector search; naive exact/floating grids were too slow and were stopped. |
| 5 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search tailored selectors or narrower frequency slabs. |
| 6 | 100x threshold/new selector | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless residual count decreases. |
| 7 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only with a new selector/lift. |
| 8 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for original leaf after transition-band bottlenecks move. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_40.md
