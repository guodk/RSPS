# Computation Audit

Classification: `server-r2-remaining-residual-runner`.

This is a high-core server runner output for the remaining closure-17
R2 q1-shard residual children. It is local computation evidence only
and needs a fresh Computation Auditor review before proof use.

It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py --mode mixed-direction-closure --direction q1 --workers 2 --max-depth 8 --constrained --output research_outputs/smoke_mixed_one_q1.md
```

## Inputs

- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_20.md`
- `research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md`

## Finite Universe

```text
input residual children parsed: 56
input mixed residual children: 52
input frequency residual children: 4
mode: mixed-direction-closure
selected mixed residual children: 1
selected frequency residual children: 0
directions: q1
tasks checked: 2
max frequency depth: 8
selected-leaf constrained audit: enabled
workers: 2
```

## Counts

```text
selector_positive: 0
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 1
hurwitz_empty: 0
hurwitz_mixed: 1
closed_or_empty_children: 0
residual_children: 2
```

## Direction Counts

```text
direction selector selected_leaf_freq selected_leaf_constrained freq_residual empty mixed closed residual
       q1        0                  0                         0             1     0     1      0        2
```

## Recommendation

Best direction by closed-child count in this packet: `q1`.

## Selector Counts

```text
NONE
```

## Selector Positive Ledger

No `selector_positive` child appears in this run.

## Selected Leaf Frequency Positive Ledger

No `selected_leaf_frequency_positive` child appears in this run.

## Selected Leaf Constrained Positive Ledger

No `selected_leaf_constrained_positive` child appears in this run.

## Frequency Residual Ledger

```text
- `mixed002:c10_C_L_02_q3H_h4H_q30_h41_q51_q51_q21_q11`: `frequency_residual`; direction=q1; side=0; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md:91; q1=[2768893/536870912,5537787/1073741824]; q2=[802815/536870912,49/32768]; q3=[4325373/4294967296,8650747/8589934592]; q5=[278527/268435456,17/16384]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(38879930844466092046895711285816732962697422205331537453120986392305109257, 60446290980731458735308800000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-50396888266405645480324643049436721, 2361183241434822606848000000000000000), index=(1, 1, 1, 1, 1, 1, 4), vertex='k2', row='hatF', slab=(Fraction(125, 256), Fraction(63, 128)), depth=8, stats=(16, 7, 8, 8))
```

## Hurwitz Empty Ledger

No `hurwitz_empty` child appears in this run.

## Hurwitz Mixed Ledger

```text
- `mixed002:c10_C_L_02_q3H_h4H_q30_h41_q51_q51_q21_q11`: `hurwitz_mixed`; direction=q1; side=1; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md:91; q1=[5537787/1073741824,1384447/268435456]; q2=[802815/536870912,49/32768]; q3=[4325373/4294967296,8650747/8589934592]; q5=[278527/268435456,17/16384]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=False, value=Fraction(-881703511000915622943475343751816486292971568936573638188534737294997451, 15111572745182864683827200000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-2520175734044024466685425199713712254879, 118059162071741130342400000000000000000000), index=(1, 1, 1, 1, 1, 1, 4), vertex='k2', row='hatF', slab=(Fraction(125, 256), Fraction(63, 128)), depth=8, stats=(16, 7, 8, 8)); lambda_feasible=0, lambda=[25201757340043252627212400151077286180428000000000000000000000000000000000000000/68882128087591474630335069019415089881922673526675688204634176392243560017,-215054614949850761637478552373760354336128000000000000000000000000000000000000/332460146915964280225559496485393040526943734240616350750424296050496491], chosen=None, min_residual=None, min_index=None, f_negative=2430, reason='bad_zero=0, upper=-215054614949850761637478552373760354336128000000000000000000000000000000000000/332460146915964280225559496485393040526943734240616350750424296050496491'
```

SERVER_R2_REMAINING_DONE output=research_outputs/smoke_mixed_one_q1.md
