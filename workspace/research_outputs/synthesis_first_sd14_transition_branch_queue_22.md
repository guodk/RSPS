# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 21 with
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_7.md`.
It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 21

```text
R2 closure 7:
  The low-q1/high-q2 children from closure 6 were split twice in q3.
  Four exact positive boxes were promoted with b_7299.
  No Hurwitz-empty child and no frequency failure was promoted.
  Four exact mixed residuals remain.
```

## Current Local Residuals

### 000x

```text
R2 low monotone boundary:
  C_L_q3H_q3H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[692223/134217728,1384447/268435456],
    q2=[401407/268435456,49/32768],
    q3=[540671/536870912,33/32768],
    q5=[69631/67108864,17/16384],
    h4=[3941/625000,2017799/320000000].

  C_H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[1384447/268435456,169/32768],
    q2=[401407/268435456,49/32768],
    q3=[270335/268435456,33/32768],
    q5=[69631/67108864,17/16384],
    h4=[3941/625000,2017799/320000000].

  M_L_q3H_q3H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[1384447/268435456,2768895/536870912],
    q2=[802815/536870912,49/32768],
    q3=[1081343/1073741824,33/32768],
    q5=[34815/33554432,69631/67108864],
    h4=[4035591/640000000,2017799/320000000].

  M_H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[2768895/536870912,169/32768],
    q2=[802815/536870912,49/32768],
    q3=[540671/536870912,33/32768],
    q5=[34815/33554432,69631/67108864],
    h4=[4035591/640000000,2017799/320000000].

R3_A:
  LLLH: 21 fifth-level residual boxes from batch 4.
  HLLL: 33 third-level residual boxes still unprocessed from batch 1.
  HLLH: 49 third-level residual boxes still unprocessed from batch 1.
  179 unprocessed second-level boxes remain unchanged.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

```text
Unchanged from queue 21:
  75 certified positives total in this area,
  38 q5/h4 high-side mixed residuals from split 6,
  higher REM16 rows and lower structured residual remainders not targeted in
  split 6.
```

### Tail Lower

```text
Unchanged from queue 21:
  smallest C_q1 branch after split 8:
    q1=[169/32768,346113/67108864],
    q2=[49/32768,1569/1048576],
    q3=[33/32768,1057/1048576],
    q5=[33/32768,529/524288],
    h4=[11/2000,old_tail_start].
  plus lower h portions below promoted starts and carried U5/U3 strips.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  Queue 22 adds another small
R2 coverage increment, but R2, R3_A, 100x, and tail lower all still have open
residuals.  Leaf closure still requires:

```text
1. close or emptily prune every residual listed above;
2. run a deterministic overlap/checksum for the local transition-band
   partition;
3. record selected-leaf, vertex, strictness, alpha-boundary, and
   local-to-BND_(2,4) assembly bridge obligations.
```

## Recommended Branch Queue

| Rank | Branch | Owner | File target | Needed evidence |
|---:|---|---|---|---|
| 1 | R2 four-child continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_8.md` | Continue q3 splitting on `C_L_q3H_q3H` and `M_L_q3H_q3H`; handle `C_H` and `M_H` by a separate high-corner route. |
| 2 | R3_A next batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_5.md` | Integrate when the running batch returns. |
| 3 | 100x q5/h4 continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_7.md` | Integrate when the running batch returns. |
| 4 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_9.md` | Integrate when the running batch returns. |
| 5 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_22.md
