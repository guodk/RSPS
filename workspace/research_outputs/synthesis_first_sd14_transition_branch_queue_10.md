# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 9 with the staged R2-only `000x` split 5 packet.
It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## Inputs Integrated

- `research_outputs/synthesis_first_sd14_transition_branch_queue_9.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_upper_residual_split_5.md`

## New Evidence Since Queue 9

```text
000x R2 low:
  The two R2 highest-corner residuals HHHH_hL and HHHH_hH were split once more
  in all four q-coordinates.
  30 new b_7299 positive boxes were promoted.
  The only remaining R2 low residuals are the two new highest-corner children:
    HHHH_hL,
    HHHH_hH,
  with q endpoints now
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384].
```

No queue-9 `100x`, `R3_A`, `R2_mid/top`, `R3_B/C`, or tail residual was
changed by this update.

## Current Local Residuals

### 000x

```text
R2 low:
  HHHH_hL:
    q1=[5407/1048576,169/32768],
    q2=[1567/1048576,49/32768],
    q3=[1055/1048576,33/32768],
    q5=[1087/1048576,17/16384],
    h4=[3941/625000,4035591/640000000].

  HHHH_hH:
    same q box,
    h4=[4035591/640000000,2017799/320000000].

R3_A:
  193 second-level q residual boxes from split 4.

Carried unchanged:
  R2_mid_1..R2_mid_4.
  R2_top_1..R2_top_7.
  R3_B1..R3_B4.
  R3_C1..R3_C4.
```

The repeated R2 pattern suggests that another q-only split will likely again
promote 15 of 16 children in each h slice and leave a smaller highest-corner
child.  A useful follow-up is to combine q shrinkage with an h-tail
`k2,Delta4` analysis, so the recurrence can be replaced by a finite boundary
certificate.

### 100x

Unchanged from queue 9 pending:

```text
research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md
```

### Tail Lower

Unchanged from queue 9 pending:

```text
research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md
```

The smallest C_q1 branch after tail split 5 remains the q5L/q1L/q3L/q2L
subcell recorded in queue 9.

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  The local transition-band
residual set is smaller than in queue 9, but there are still open local
residuals in `000x`, `100x`, and tail lower.  Leaf closure still requires full
local residual closure, deterministic overlap/checksum, and the
selected-leaf/vertex/strictness assembly bridge.

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | Replace or continue R2 highest-corner recurrence | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md` | h-tail or Delta4-shape certificate; fallback one more q split only if recorded as staged progress. |
| 2 | Finish R3_A batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_1.md` | Stage exact parent-batch counts and promoted/residual boxes. |
| 3 | Finish tail U5/U3 carried batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 4 | Finish 100x structural split 4 | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_4.md` | Prefix/staircase or exact local Delta4-boundary certificates. |
| 5 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_10.md
