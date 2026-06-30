# Computation Audit

Classification: `server-r2-frequency-tail-q1-runner`.

This is a high-core server runner output for the four audited q1 side-1
frequency residual children. It uniformly subdivides only q1 and replays
the exact Bernstein selector tests.

It is local computation evidence only: not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.
Have a Computation Auditor review this packet before proof use.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_frequency_tail_server_parallel.py --input research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md --levels 0 --workers 2 --max-depth 8 --constrained --output research_outputs/smoke_frequency_tail_one_depth8.md
```

## Finite Universe

```text
input file: research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md
q1 side-1 frequency residual parents parsed: 1
q1 subdivision levels: 0
q1 leaves per parent: 1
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

## Parent 1

```text
label: frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10
source: research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md:112
closed_or_empty_children: 0
residual_children: 1
selector_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 1
hurwitz_mixed: 0
```

## Selector Positive Ledger

No `selector_positive` child appears in this run.

## Selected Leaf Frequency Positive Ledger

No `selected_leaf_frequency_positive` child appears in this run.

## Selected Leaf Constrained Positive Ledger

No `selected_leaf_constrained_positive` child appears in this run.

## Frequency Residual Ledger

```text
- `tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf0_of_1`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_split_all_depth28.md:112; q1=[11075581/2147483648,5537791/1073741824]; q2=[1605629/1073741824,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(2534803725950108226466608961794651714248832057792722501090812541158322313106023353007, 132922799578491587290380706028034457600000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-6299687134833861477955207846449367, 295147905179352825856000000000000000), index=(1, 1, 1, 1, 1, 1, 4), vertex='k2', row='hatF', slab=(Fraction(125, 256), Fraction(63, 128)), depth=8, stats=(16, 7, 8, 8))
```

## Hurwitz Empty Ledger

No `hurwitz_empty` child appears in this run.

## Hurwitz Mixed Ledger

No `hurwitz_mixed` child appears in this run.

SERVER_R2_FREQUENCY_TAIL_DONE output=research_outputs/smoke_frequency_tail_one_depth8.md
