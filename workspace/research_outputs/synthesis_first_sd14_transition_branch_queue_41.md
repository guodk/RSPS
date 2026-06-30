# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 40 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_1.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 40

R3_A LLLH batch9 parent1 frequency replay:

```text
parent1 seventh-level children certified positive by frequency replay: 14
frequency residuals: 0
```

The two unclosed children of parent1 were the `HHHL` and `HHHH`
Hurwitz-mixed children from the Hurwitz probe.  The direction probe on these
two children gave:

```text
q1: 2 Hurwitz-positive, 2 Hurwitz-mixed
q2: 2 Hurwitz-positive, 2 Hurwitz-mixed
q3: 2 Hurwitz-positive, 2 Hurwitz-mixed
q5: 1 Hurwitz-positive, 3 Hurwitz-mixed
```

The adopted q1 peel then certified the two low-q1 halves by `b_7299` and left
the two high-q1 halves mixed:

```text
input mixed children: 2
q1 children checked: 4
selector-positive children: 2
frequency residual children: 0
Hurwitz-empty children: 0
k2,Delta4 mixed children: 2
```

Thus the first batch9 parent has been locally replaced by:

```text
14 original seventh-level children certified positive by frequency replay,
2 q1-peel children certified positive,
2 q1-peel k2,Delta4 mixed residuals.
```

## Current Local Residuals

### 000x R2 Frequency

Unchanged from queue 40:

```text
6 frequency residuals from closure 18,
plus 1 q1-shard frequency residual from closure 19.
```

### 000x R2 Mixed

Unchanged from queue 40:

```text
closure-17 mixed residual rows processed by q1 shard closures: 40 of 140.

new selector-positive children from closure 19/20: 27.
new residual children from closure 19/20: 53
  1 frequency residual,
  52 k2,Delta4 mixed.

unprocessed closure-17 mixed residual rows: 100.
```

### 000x R3_A

LLLH batch9 refined state:

```text
batch9 sixth-level residual boxes before queue 40: 28.

parent1:
  closed positive descendants: 16
  remaining descendants: 2 q1-high k2,Delta4 mixed children.

parents 2-7 after Hurwitz-only probe:
  Hurwitz-positive seventh-level children awaiting frequency replay: 52
  Hurwitz-mixed seventh-level children awaiting direction split: 44

batch9 parents not yet touched by Hurwitz probe: 21 sixth-level boxes.
```

Other R3_A ledgers are unchanged:

```text
21 seventh-level mixed residuals from sixth-batch 1.
57 seventh-level mixed residuals from sixth-batch 2.
122 seventh-level mixed residuals from sixth-batch 3.
41 seventh-level mixed residuals from sixth-batch 4.
4 eighth-level frequency residuals from sixth-batch 3 frequency closure.
12 sixth-level residual boxes from batch 10.
28 sixth-level residual boxes from batch 11.
HLLL: 33 third-level residual boxes.
HLLH: 49 third-level residual boxes.
179 unprocessed R3_A second-level boxes.
```

### 100x And Tail Lower

Unchanged from queue 40.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current work has closed
one batch9 parent only partially: all but two of its refined descendants now
have local positive certificates.

The live local bottlenecks are:

```text
R3_A batch9 parent1: two q1-high k2,Delta4 mixed descendants.
R3_A batch9 parents 2-3: mostly Hurwitz-positive, ready for frequency replay.
R3_A batch9 parents 4-7: mixed-heavy, need direction splitting before replay.
R2: q1 extraction gives positives but grows mixed/frequency residuals.
WSPR-region-first: source-backed, but still lacks an optimized common-WSPR oracle.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A batch9 parents 2-3 frequency replay | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_2.md` | Replay compactified frequency only for the 29 Hurwitz-positive children from parents 2-3; parent2 has 14 and parent3 has 15. |
| 2 | R3_A batch9 parent1 high-q1 staircase | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_2.md` | Continue peeling the two q1-high mixed children, preferably by another q1 split unless a new direction probe improves it. |
| 3 | R3_A batch9 parents 4-7 mixed direction probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_2.md` | Probe directions on the 41 mixed children from parents 4-7 before choosing a split policy. |
| 4 | R2 mixed direction probe for rows 21-40 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_19.md` | Since q1 was weak on shard 2, compare directions before any further split. |
| 5 | R2 frequency residual selector/WSPR route | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_wspr_oracle_19.md` | Need optimized common-WSPR or new selector search; naive exact/floating grids were too slow and were stopped. |
| 6 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search tailored selectors or narrower frequency slabs. |
| 7 | 100x threshold/new selector | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless residual count decreases. |
| 8 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only with a new selector/lift. |
| 9 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after transition-band bottlenecks move. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_41.md
