# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 41 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_2.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent23_q2_peel_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_2.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 41

R3_A LLLH batch9 parents 2-3 frequency replay:

```text
parents replayed: 2-3
seventh-level children checked by Hurwitz gate: 32
Hurwitz-positive children sent to frequency replay: 29
frequency-positive children: 29
frequency-residual children: 0
Hurwitz-mixed children carried: 3
```

Direction probe for those three mixed carry boxes:

```text
q1: hurwitz_positive=2, hurwitz_empty=0, hurwitz_mixed=4
q2: hurwitz_positive=3, hurwitz_empty=0, hurwitz_mixed=3
q3: hurwitz_positive=3, hurwitz_empty=0, hurwitz_mixed=3
q5: hurwitz_positive=1, hurwitz_empty=0, hurwitz_mixed=5
```

The adopted q2 peel for parents 2-3 gave:

```text
input mixed children: 3
q2 children checked: 6
selector-positive children: 3
frequency residual children: 0
Hurwitz-empty children: 0
k2,Delta4 mixed children: 3
```

Parent1 second q1 peel gave:

```text
input q1-high mixed children: 2
second q1 children checked: 4
selector-positive children: 2
frequency residual children: 0
Hurwitz-empty children: 0
k2,Delta4 mixed children: 2
```

## Refined Batch9 Status

For the first three batch9 parents:

```text
parent1:
  original frequency positives: 14
  q1-peel positives: 4
  remaining mixed carry: 2 q1-high-high k2,Delta4 children

parents2-3:
  original frequency positives: 29
  q2-peel positives: 3
  remaining mixed carry: 3 q2-high k2,Delta4 children

subtotal:
  positive certificates: 50
  frequency residuals: 0
  remaining mixed carry: 5
```

These five carry boxes are boundary mixed boxes: the rectangular Hurwitz
certificate fails at the same `k2,Delta4` pattern, while adjacent lower halves
are certified positive.  Continuing pure dyadic peeling is expected to produce
a staircase unless a constrained boundary certificate is added.

For batch9 parents 4-7, queue 41 remains unchanged:

```text
Hurwitz-positive seventh-level children awaiting frequency replay: 23
Hurwitz-mixed seventh-level children awaiting direction split: 41
```

For batch9 parents 8-28:

```text
not yet touched by the Hurwitz-only probe: 21 sixth-level boxes.
```

## Other Local Residuals

Unchanged from queue 41:

```text
R2 frequency: 7 local frequency residuals.
R2 mixed: 100 closure-17 mixed rows unprocessed, plus 52 mixed and 1 frequency residual from processed q1 shards.
R3_A earlier carries: 21 + 57 + 122 + 41 seventh-level mixed residuals and 4 eighth-level frequency residuals.
R3_A batch10/batch11: 12 + 28 sixth-level residual boxes.
HLLL/HLLH/second-level: 33 + 49 + 179 residual boxes.
100x and tail-lower: unchanged.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The current local work shows
that first-SD14 transition-band `R3_A` batch9 is not blocked by frequency
positivity for the Hurwitz-positive children; the active obstruction is the
rectangular `k2,Delta4` Hurwitz gate near the leaf boundary.

The next certificate needs to use the leaf's Hurwitz constraint instead of
requiring the entire ambient rectangle to satisfy `Delta4>0`.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A batch9 constrained boundary audit for the five carry boxes | Computation/Sketch | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_carry_audit_1.md` | Extract active `k2,Delta4` and `hatF` rows on the five carry boxes; test whether a constrained certificate of the form `hatF >= C*Delta4 + positive` or a boundary-face certificate can replace infinite dyadic peeling. |
| 2 | R3_A batch9 parents 4-7 direction probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_3.md` | Probe directions on the 41 mixed children from parents 4-7 before selecting split directions. |
| 3 | R3_A batch9 parents 4-7 frequency replay | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md` | Replay compactified frequency for the 23 Hurwitz-positive children from parents 4-7. |
| 4 | R2 mixed direction probe for rows 21-40 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_19.md` | Since q1 was weak on shard 2, compare directions before any further split. |
| 5 | R2 frequency residual selector/WSPR route | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_wspr_oracle_19.md` | Need optimized common-WSPR or new selector search; naive exact/floating grids were too slow and were stopped. |
| 6 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search tailored selectors or narrower frequency slabs. |
| 7 | 100x threshold/new selector | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless residual count decreases. |
| 8 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only with a new selector/lift. |
| 9 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after transition-band bottlenecks move. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_42.md
