# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet processes the three `000x` `R3_A` `LLLH`
seventh-level frequency residual boxes left by sixth-batch 2.  It uses
the same endpoint convention and selector as the earlier R3_A residual
batches.  It does not process the twenty-one seventh-level residuals
left by sixth-batch 1, the fifty-seven seventh-level mixed residuals
left by sixth-batch 2, the ninety-five sixth-level residuals left by
batches 7 through 11, `HLLL`, `HLLH`, unprocessed second-level
`R3_A` boxes, `R2`, `R2_mid_*`, `R2_top_*`, `R3_B*`, `R3_C*`,
`100x`, or tail residuals.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Input Residual Source

Input residuals come from `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2.md`.  They are exactly the three
seventh-level residuals marked with frequency blockers in that packet's
residual ledger.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The one-off replay helper is
`research_outputs/run_r3a_lllh_sixth_batch_2_frequency_closure_1.py`;
it only imports the
existing checker API and writes this report.

```text
b_7299=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

For each eighth-level child, the replay first checked `k2,Delta4`
emptiness, then all-vertex `Delta4` positivity with degree
`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with
degree `(1,1,1,1,1,1,5)` and `max_depth=16`.

## Selected Seventh-Level Frequency Residuals

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH:
  q1=[21565/4194304,10783/2097152]
  q2=[3103/2097152,6207/4194304]
  q3=[4159/4194304,65/65536]
  q5=[4199/4194304,525/524288]

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL:
  q1=[21567/4194304,337/65536]
  q2=[6205/4194304,3103/2097152]
  q3=[4159/4194304,65/65536]
  q5=[2099/2097152,4199/4194304]

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL:
  q1=[21563/4194304,5391/1048576]
  q2=[6207/4194304,97/65536]
  q3=[4159/4194304,65/65536]
  q5=[525/524288,4201/4194304]
```

## Split Strategy

Each selected seventh-level residual was split once in each q coordinate.
An eighth-level label `F in {L,H}^4` means that `q1,q2,q3,q5` use the
lower or upper half of the displayed seventh-level intervals according
to the four bits of `F`; `alpha` and `h4` remain unchanged.

## Classification Counts

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL: 16 eighth-level children:
      15 positive, 0 Hurwitz-empty, 1 frequency residual, 0 mixed residual.

Sixth-batch-2 frequency-closure-1 subtotal: 3 seventh-level boxes -> 48 eighth-level children:
      45 positive, 0 Hurwitz-empty, 3 frequency residual, 0 mixed residual.
```

## Positive Children

For each group below, all listed eighth-level labels passed all-vertex
`Delta4>0` and compactified frequency positivity with `b_7299`.  The
displayed rows are the exact minimum rows over the positive labels in
that group.

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    28986373867106168783596906525473544614190905089958718682189948529057359/1237940039285380274899124224000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    1031038389692467800994531900191218937/309485009821345068724781056000000000000000

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    28919083041688164036404542228968578362389018022936851227739246742823/1208925819614629174706176000000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    2195217957230252960732525968782178227/618970019642690137449562112000000000000000

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL:
  positive eighth-level labels:
    LLLL, LLLH, LLHL, LLHH, LHLL, LHLH, LHHL, LHHH,
    HLLL, HLLH, HLHL, HLHH, HHLL, HHLH, HHHL.
  least Hurwitz row over positive labels:
    child HHHL, vertex k2, Delta4, idx (4,2,2,2,2,2,0),
    1417977372293617522858374371642696145936645326399188810545681217959907/61897001964269013744956211200000000000000000000000000000000000000000000000
  least frequency row over positive labels:
    child HHHL, vertex k2, hatF, idx (1,1,1,1,1,1,4), slab [4025/8192,8051/16384], depth 14, stats (48,26,22,14),
    1928935601539618243245601631982697521/618970019642690137449562112000000000000000
```

## Empty Ledger

No Hurwitz-empty eighth-level child was classified in this closure.

## Residual Ledger

Every residual below remains mixed at the exact `k2,Delta4` gate unless
explicitly marked as a frequency residual.

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH/HHHH:
  q1=[43131/8388608,10783/2097152]
  q2=[12413/8388608,6207/4194304]
  q3=[8319/8388608,65/65536]
  q5=[8399/8388608,525/524288]
  frequency blocker:
    vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [32203/65536,8051/16384], depth 16, stats (29,12,16,16)
    -18410369260167063020929062522030586897/39614081257132168796771975168000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    193242779378457304715418212241759857696263321399559914096039100213668245421193007/3323069989462289682259517650700861440000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL/HHHH:
  q1=[43135/8388608,337/65536]
  q2=[12411/8388608,3103/2097152]
  q3=[8319/8388608,65/65536]
  q5=[8397/8388608,4199/4194304]
  frequency blocker:
    vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [32203/65536,8051/16384], depth 16, stats (29,12,16,16)
    -9177693835306719589536066467086526107/39614081257132168796771975168000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    4831113987449793491667692775091375387166545955163833409522641047462243162644482863/83076749736557242056487941267521536000000000000000000000000000000000000000000000000

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL/HHHH:
  q1=[43127/8388608,5391/1048576]
  q2=[12415/8388608,97/65536]
  q3=[8319/8388608,65/65536]
  q5=[8401/8388608,4201/4194304]
  frequency blocker:
    vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [32203/65536,8051/16384], depth 16, stats (29,12,16,16)
    -27643044685027406452322058576974647687/39614081257132168796771975168000000000000000
  empty upper:
    vertex k2, Delta4, idx (0,0,0,0,0,0,0)
    4831024977497456416169186353589854635020650152092570441539383668583984875649794527/83076749736557242056487941267521536000000000000000000000000000000000000000000000000
```

All residuals keep the common `alpha` and `h4` intervals displayed in
the input section.

## Carry Forward

The three sixth-batch-2 `LLLH` seventh-level frequency residual boxes
are now replaced by the 3 eighth-level residual boxes
listed above.  The remaining carried residual groups are unchanged.

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  95 sixth-level residual boxes are still carried unchanged:
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 from batch 10,
    28 from batch 11.
  21 seventh-level residual boxes from sixth-batch 1 are carried unchanged:
    0 frequency residual,
    21 mixed residual.
  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.
  3 eighth-level residual boxes are newly carried from this packet:
    3 frequency residual,
    0 mixed residual.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

This packet does not assert any global closure or branch exhaustion.

COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_closure_1.md
