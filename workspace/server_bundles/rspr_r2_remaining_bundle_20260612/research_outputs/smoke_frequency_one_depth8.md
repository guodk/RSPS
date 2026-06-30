# Computation Audit

Classification: `server-r2-remaining-residual-runner`.

This is a high-core server runner output for the remaining closure-17
R2 q1-shard residual children. It is local computation evidence only
and needs a fresh Computation Auditor review before proof use.

It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py --mode frequency-depth --direction all --workers 2 --max-depth 8 --constrained --output research_outputs/smoke_frequency_one_depth8.md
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
mode: frequency-depth
selected mixed residual children: 0
selected frequency residual children: 1
directions: 
tasks checked: 1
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
hurwitz_mixed: 0
closed_or_empty_children: 0
residual_children: 1
```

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
- `frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md:81; q1=[2768895/536870912,5537791/1073741824]; q2=[1605629/1073741824,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(2534803725950108226466608961794651714248832057792722501090812541158322313106023353007, 132922799578491587290380706028034457600000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-6299687134833861477955207846449367, 295147905179352825856000000000000000), index=(1, 1, 1, 1, 1, 1, 4), vertex='k2', row='hatF', slab=(Fraction(125, 256), Fraction(63, 128)), depth=8, stats=(16, 7, 8, 8))
```

## Hurwitz Empty Ledger

No `hurwitz_empty` child appears in this run.

## Hurwitz Mixed Ledger

No `hurwitz_mixed` child appears in this run.

SERVER_R2_REMAINING_DONE output=research_outputs/smoke_frequency_one_depth8.md
