# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 42 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_carry_audit_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_split_probe_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_boundary_blocker_selector_1.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 42

The five `k2,Delta4` mixed carry boxes left by batch9 parents 1-3 were audited
with constrained Bernstein certificates on the active `k2,hatF` frequency
slabs.

With fixed `b_7299`, four of the five carry boxes admit a one-constraint
certificate

```text
hatF(k2,b_7299) - lambda * Delta4(k2) > 0,  lambda >= 0.
```

The remaining carry box was:

```text
P1/HHHL_q11_q11.
```

Single-coordinate splits in q1, q2, q3, q5, and h4 all showed the same
staircase pattern:

```text
one low half selector-positive,
one high half still blocked.
```

That blocker is closed by reusing the R2-boundary perturbation selector

```text
q(s) = s^5
     + 37599629/5000 s^4
     + 200199547/20000 s^3
     + 100100999/10000 s^2
     + 729900183/100000 s
     + 89999101/1000000000,
```

with the same one-constraint certificate shape.

## Refined Batch9 Status

For batch9 parents 1-3:

```text
ordinary positive certificates before boundary audit: 50
boundary carry boxes: 5
  closed by b_7299 constrained certificate: 4
  closed by R2-perturbation constrained certificate: 1
frequency residuals: 0
unclosed mixed carry: 0
```

This closure is conditional on the leaf Hurwitz constraint `Delta4(k2)>0`.
It is not a rectangular Hurwitz-positive certificate for the ambient boxes.
This distinction is important: the boxes cross the Hurwitz boundary, but the
selected `BND_(2,4)` leaf only needs the Hurwitz-feasible part.

For batch9 parents 4-7, queue 42 remains unchanged:

```text
Hurwitz-positive seventh-level children awaiting frequency replay: 23
Hurwitz-mixed seventh-level children awaiting direction split: 41
```

For batch9 parents 8-28:

```text
not yet touched by the Hurwitz-only probe: 21 sixth-level boxes.
```

## Other Local Residuals

Unchanged from queue 42:

```text
R2 frequency: 7 local frequency residuals.
R2 mixed: 100 closure-17 mixed rows unprocessed, plus 52 mixed and 1 frequency residual from processed q1 shards.
R3_A earlier carries: 21 + 57 + 122 + 41 seventh-level mixed residuals and 4 eighth-level frequency residuals.
R3_A batch10/batch11: 12 + 28 sixth-level residual boxes.
HLLL/HLLH/second-level: 33 + 49 + 179 residual boxes.
100x and tail-lower: unchanged.
```

## Route Impact

The active lesson is that boundary-crossing boxes should not be forced through
rectangular Hurwitz positivity.  On these boxes, the usable local certificate
has the form:

```text
ambient frequency row = positive Bernstein remainder
                        + lambda * active Hurwitz determinant.
```

This is directly aligned with the selected-leaf semantics because the leaf
already imposes the Hurwitz determinant as a strict constraint.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The first three parents of
R3_A LLLH batch9 are locally closed under the selected-leaf Hurwitz constraint,
but batch9 parents 4-28 and the other R2/R3/100x/tail ledgers remain open.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A batch9 parents 4-7 direction and constrained-boundary probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_mixed_direction_probe_3.md` | Probe directions on the 41 mixed children from parents 4-7 and immediately test constrained certificates on boundary carry boxes. |
| 2 | R3_A batch9 parents 4-7 frequency replay | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md` | Replay compactified frequency for the 23 Hurwitz-positive children from parents 4-7. |
| 3 | R3_A batch9 parents 8-14 Hurwitz probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md` | Extend the Hurwitz-only split classification to another seven batch9 parents, keeping frequency and mixed lanes separate. |
| 4 | R2 mixed direction probe for rows 21-40 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_19.md` | Since q1 was weak on shard 2, compare directions before any further split. |
| 5 | R2 frequency residual selector/WSPR route | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_wspr_oracle_19.md` | Need optimized common-WSPR or new selector search; naive exact/floating grids were too slow and were stopped. |
| 6 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search tailored selectors or narrower frequency slabs. |
| 7 | 100x threshold/new selector | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless residual count decreases. |
| 8 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only with a new selector/lift. |
| 9 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after transition-band bottlenecks move. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_43.md
