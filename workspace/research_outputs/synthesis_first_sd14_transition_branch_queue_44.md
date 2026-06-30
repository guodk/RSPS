# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 43 with:

```text
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_3.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent4_boundary_audit_1.md
research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent57_boundary_audit_1.md
```

It is local `BND_(2,4)` first-SD14 transition-band evidence only. It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 43

Batch9 parents 4-7 were processed by the same selected-leaf pipeline used for
parents 1-3:

```text
ordinary Hurwitz-positive children -> fixed b_7299 frequency replay,
Hurwitz-mixed children -> constrained certificate
  hatF(k2, b_7299) - lambda * Delta4(k2) > 0, lambda >= 0.
```

The frequency replay packet recomputed exact Hurwitz status for all 64
seventh-level children from parents 4-7.  It found:

```text
Hurwitz-positive children sent to frequency replay: 23
frequency-positive children: 23
frequency residuals: 0
Hurwitz-mixed children carried: 41
```

The mixed carry ledger then closed completely:

```text
parent4 mixed children: 12 closed by b_7299 constrained certificate
parents5-7 mixed children: 29 closed by b_7299 constrained certificate
R2-perturbation selector needed: 0
blocked carry boxes: 0
```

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

For batch9 parents 4-7:

```text
ordinary frequency certificates: 23
boundary carry boxes: 41
  closed by b_7299 constrained certificate: 41
frequency residuals: 0
unclosed mixed carry: 0
```

Therefore the first seven batch9 sixth-level parents are locally closed under
the selected-leaf Hurwitz constraint `Delta4(k2)>0`.

This remains a leaf-feasible closure, not a rectangular Hurwitz-positive
closure for the ambient boxes.  The crucial certificate form is:

```text
hatF = positive Bernstein remainder + lambda * Delta4(k2).
```

On the selected leaf, `Delta4(k2)>0`, so the frequency row is positive on the
feasible part even when the ambient rectangle crosses the Hurwitz boundary.

For batch9 parents 8-28:

```text
not yet touched by the Hurwitz-only probe: 21 sixth-level boxes.
```

## Other Local Residuals

Unchanged from queue 43:

```text
R2 frequency: 7 local frequency residuals.
R2 mixed: 100 closure-17 mixed rows unprocessed, plus 52 mixed and 1 frequency residual from processed q1 shards.
R3_A earlier carries: 21 + 57 + 122 + 41 seventh-level mixed residuals and 4 eighth-level frequency residuals.
R3_A batch10/batch11: 12 + 28 sixth-level residual boxes.
HLLL/HLLH/second-level: 33 + 49 + 179 residual boxes.
100x and tail-lower: unchanged.
```

## Route Impact

The main bottleneck has shifted.  Batch9 no longer needs a direction-split
staircase for parents 1-7: mixed boxes should first be tested against the
leaf-constraint certificate.  This reduces the local closure problem to a
repeatable two-lane finite audit:

```text
Lane A: Hurwitz-positive child -> ordinary b_7299 frequency positivity.
Lane B: Hurwitz-mixed child -> b_7299 constrained Bernstein certificate.
Fallback: R2-perturbation constrained selector only if Lane B blocks.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The strongest current
progress is that the first seven R3_A LLLH batch9 parents are closed in the
selected-leaf sense.  The immediate remaining work inside batch9 is parents
8-28, followed by the older R2/R3/100x/tail ledgers.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R3_A batch9 parents 8-14 Hurwitz probe | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_2.md` | Extend exact Hurwitz classification to the next seven batch9 parents and split children into ordinary-frequency and constrained-boundary lanes. |
| 2 | R3_A batch9 parents 8-14 frequency replay | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_frequency_replay_4.md` | Replay fixed `b_7299` on Hurwitz-positive children from parents 8-14. |
| 3 | R3_A batch9 parents 8-14 boundary carry audit | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent814_boundary_audit_1.md` | Apply the constrained `hatF-lambda*Delta4` test to all Hurwitz-mixed children. |
| 4 | R3_A batch9 parents 15-21 same pipeline | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_hurwitz_probe_3.md` | Continue the repeatable two-lane batch9 closure if parents 8-14 do not produce a new blocker. |
| 5 | R2 mixed direction/constrained probe for rows 21-40 | Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q5q2_direction_probe_19.md` | Reuse the constrained-boundary lesson before committing to more q1 staircase splits. |
| 6 | R2 frequency residual selector/WSPR route | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_frequency_residual_wspr_oracle_19.md` | Need optimized common-WSPR or new selector search; naive exact/floating grids were too slow and were stopped. |
| 7 | R3_A four eighth-level frequency residuals | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_3_frequency_closure_2.md` | Search tailored selectors or narrower frequency slabs. |
| 8 | 100x threshold/new selector | Sketcher/Computation | `research_outputs/computation_first_sd14_transition_qbits_100x_threshold_or_selector_18.md` | Avoid more pure q5/h4 staircase unless residual count decreases. |
| 9 | Tail lower selector or WSPR/lift certificate | Computation | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_17.md` | Continue only with a new selector/lift. |
| 10 | Full `BND_(2,4)` alpha-exterior shard streams | Computation | existing rank-381/rank-383/rank-384 shard targets | Needed for the original leaf after transition-band bottlenecks move. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_44.md
