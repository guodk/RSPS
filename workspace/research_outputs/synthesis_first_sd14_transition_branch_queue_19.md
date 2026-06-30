# Route Synthesis

Classification: `restartable-branch-queue`.

This synthesis updates queue 18 with:

- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_5.md`
- `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_8.md`

It is local `BND_(2,4)` first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-common-`P^5` obstruction, and not
branch exhaustion.

## New Evidence Since Queue 18

```text
R2 closure 5:
  The two queue-18 R2 mixed residuals were each split by the q1/q2/q3
  disjoint staircase.
  Six exact positive boxes were promoted with b_7299.
  Two narrower mixed residuals remain.

Tail lower split 8:
  The split-7 smallest C_q1 lower residual was split in the same
  q5 -> q1 -> q3 -> q2 pattern.
  Four improved k2,Delta4 Hurwitz-empty tail rows were promoted.
  Five Hurwitz-positive lower prefixes were found, but all fail b_7299
  frequency replay; no positive selector box was promoted.
  The new smallest tail residual is narrower in q1,q2,q3,q5.
```

## Current Local Residuals

### 000x

```text
R2 low monotone boundary:
  C_q1H_q2H_q3H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[692223/134217728,169/32768],
    q2=[200703/134217728,49/32768],
    q3=[135167/134217728,33/32768],
    q5=[69631/67108864,17/16384],
    h4=[3941/625000,2017799/320000000].
    mixed k2,Delta4 rows remain.

  M_q1H_q2H_q3H:
    alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
    q1=[1384447/268435456,169/32768],
    q2=[401407/268435456,49/32768],
    q3=[270335/268435456,33/32768],
    q5=[34815/33554432,69631/67108864],
    h4=[4035591/640000000,2017799/320000000].
    mixed k2,Delta4 rows remain.

R3_A:
  unchanged from queue 18 until batch 4 reports:
    82 unprocessed third-level residual boxes,
    7 fourth-level residual boxes from the LLLH prefix,
    179 unprocessed second-level boxes.

Carried unchanged:
  R2_mid_1..R2_mid_4,
  R2_top_1..R2_top_7,
  R3_B1..R3_B4,
  R3_C1..R3_C4.
```

### 100x

```text
Unchanged from queue 18 until split 6 reports:
  33 certified positives total in this area;
  R1000_REM16_R08_RES_LOWQ3_RIGHT,
  R1000_REM16_R08_RES_HIGHQ3_ALL,
  three zero-prefix mixed blockers,
  higher REM16 rows and carried split-4 remainders.
```

### Tail Lower

```text
Smallest C_q1 branch after split 8:
  q5L_q1L_q3L_q2L lower h residual:
    q1=[169/32768,346113/67108864],
    q2=[49/32768,1569/1048576],
    q3=[33/32768,1057/1048576],
    q5=[33/32768,529/524288],
    h4=[11/2000,old_tail_start].

Lower h portions below the four newly promoted split-8 starts remain open:
  q5H below 1224185771540189548435606068129/193428131138340667952988160000000,
  q5L_q1H below 306118621675615895639121898291/48357032784585166988247040000000,
  q5L_q1L_q3H below 305737063836221274256751792647/48357032784585166988247040000000,
  q5L_q1L_q3L_q2H below 611578880867283875235989566571/96714065569170333976494080000000.

Carried unchanged:
  lower h portions below split-4 through split-7 starts;
  other C_q1_unit_00 lower residuals;
  U5 q3L_q2L_q1L_q5L strips for 0100,0101,0010,0011;
  U3 q3L_q2L_q1L_q5L strips for 1100,1101,1010,1011.
```

## BND_(2,4) Leaf Status

The original `BND_(2,4)` leaf remains unsolved.  Queue 19 adds further local
coverage in R2 and tail lower, but open residuals remain in all active zones.
Leaf closure still requires:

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
| 1 | R2 two-child continuation | Computation/Sketcher | `research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_6.md` | Test h4/q5 splitting on `C_q1H_q2H_q3H` and `M_q1H_q2H_q3H`; continue q1/q2/q3 staircase only where h4 still does not separate. |
| 2 | Continue R3_A mixed-level batch | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_residual_batch_4.md` | Integrate when the running batch returns. |
| 3 | 100x shape route for mixed blockers | Computation Auditor | `research_outputs/computation_first_sd14_transition_qbits_100x_near_q2q3_residual_split_6.md` | Integrate when the running batch returns. |
| 4 | Tail C_q1 low-low continuation | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_regions_split_9.md` | Continue q5/q1/q3/q2 directed split in the new smallest C_q1 residual; the b_7299 lower-prefix route failed in split 8. |
| 5 | Tail U5/U3 carried strips | Computation Auditor | `research_outputs/computation_first_sd14_transition_tail_lower_u5u3_batch_1.md` | Stage exact progress for U5/U3 `q1L_q5L` strips. |
| 6 | Local transition-band checksum and BND_(2,4) assembly bridge | Computation/Sketcher | `research_outputs/sketch_first_sd14_transition_local_checksum_1.md` | Only after all residuals are closed or explicitly pruned. |

SYNTHESIS_DONE output=research_outputs/synthesis_first_sd14_transition_branch_queue_19.md
