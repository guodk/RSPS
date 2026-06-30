# Computation Audit

Classification: `restartable-local-computation-packet`.

This packet closes the three `000x` `R3_A` `LLLH` eighth-level
frequency residual boxes left by sixth-batch-2 frequency-closure-1.
It uses the existing selector `b_001` and does not process any other
`R3_A` branch, `R2`, `100x`, or tail residual.

This is a local computation packet.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Input Residual Source

Input residuals come from `research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_closure_1.md`.  They are exactly the three
eighth-level residuals marked with frequency blockers in that packet's
residual ledger.

## Checker

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The one-off replay helper is
`research_outputs/run_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.py`.

```text
b_001=s^5+7520s^4+10010s^3+10010s^2+7299s+1/100.
```

For each eighth-level box, the replay first checked `k2,Delta4`
emptiness, then all-vertex `Delta4` positivity with degree
`(4,2,2,2,2,2,0)`, and finally compactified frequency positivity with
`b_001`, degree `(1,1,1,1,1,1,5)`, and `max_depth=18`.

## Selected Eighth-Level Frequency Residuals

Common intervals:

```text
alpha=[47045479961/1000000000000,23522739981/500000000000]
h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]
```

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH/HHHH:
  q1=[43131/8388608,10783/2097152]
  q2=[12413/8388608,6207/4194304]
  q3=[8319/8388608,65/65536]
  q5=[8399/8388608,525/524288]

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL/HHHH:
  q1=[43135/8388608,337/65536]
  q2=[12411/8388608,3103/2097152]
  q3=[8319/8388608,65/65536]
  q5=[8397/8388608,4199/4194304]

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL/HHHH:
  q1=[43127/8388608,5391/1048576]
  q2=[12415/8388608,97/65536]
  q3=[8319/8388608,65/65536]
  q5=[8401/8388608,4201/4194304]
```

## Classification Counts

```text
Selector-closure subtotal: 3 eighth-level boxes -> 3 certified boxes:
      3 positive, 0 Hurwitz-empty, 0 frequency residual, 0 mixed residual.
```

## Positive Ledger

Every listed positive box passed all-vertex `Delta4>0` and
compactified frequency positivity with `b_001`.

```text
LLLH/HHHH/HHHL/HHHL/HHHH/LHHH/HLHH/HHHH:
  Hurwitz row:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    6376696051747754757090503515962596858068691153948513165464159572810383/1237940039285380274899124224000000000000000000000000000000000000000000000000
  frequency row:
    selector b_001, vertex k2, hatF, idx (1,1,1,1,1,1,1), slab [64407/131072,8051/16384], depth 17, stats (54,29,25,17)
    118935887581321164081728963545129981287/405648192073033408478945025720320000000000000

LLLH/HHHH/HHHL/HHHL/HHHH/HLHH/HHHL/HHHH:
  Hurwitz row:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    1367859266684654190890435654567358299926949914564919849622406302931/241785163922925834941235200000000000000000000000000000000000000000000000
  frequency row:
    selector b_001, vertex k2, hatF, idx (1,1,1,1,1,1,3), slab [32203/65536,8051/16384], depth 16, stats (52,28,24,16)
    4548296185513893104869715150631334677/39614081257132168796771975168000000000000000

LLLH/HHHH/HHHL/HHHH/LHHL/HHHL/HHHL/HHHH:
  Hurwitz row:
    vertex k2, Delta4, idx (4,2,2,2,2,2,0)
    287494670220247325132678891628814042036697797939581950612507529000931/61897001964269013744956211200000000000000000000000000000000000000000000000
  frequency row:
    selector b_001, vertex k2, hatF, idx (1,1,1,1,1,1,1), slab [64407/131072,8051/16384], depth 17, stats (54,29,25,17)
    26028541536452021144902889331277569969/405648192073033408478945025720320000000000000
```

## Residual Ledger

No residual remains from this selector closure.

## Carry Forward

The three eighth-level frequency residual boxes from
sixth-batch-2 frequency-closure-1 are now certified positive by
`b_001`.  The remaining carried residual groups are unchanged.

```text
LLLH:
  0 fifth-level residual boxes remain unprocessed.
  95 sixth-level residual boxes are still carried unchanged:
    18 from batch 7,
    9 from batch 8,
    28 from batch 9,
    12 from batch 10,
    28 from batch 11.
  21 seventh-level mixed residual boxes from sixth-batch 1 are carried unchanged.
  57 seventh-level mixed residual boxes from sixth-batch 2 are carried unchanged.
  0 eighth-level residual boxes remain from this selector closure:
    0 frequency residual,
    0 mixed residual.

HLLL: 33 third-level residual boxes still unprocessed from batch 1.
HLLH: 49 third-level residual boxes still unprocessed from batch 1.

The 179 unprocessed R3_A second-level boxes are unchanged.
```

This packet does not assert any global closure or branch exhaustion.

COMPUTATION_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_sixth_batch_2_frequency_selector_closure_1.md
