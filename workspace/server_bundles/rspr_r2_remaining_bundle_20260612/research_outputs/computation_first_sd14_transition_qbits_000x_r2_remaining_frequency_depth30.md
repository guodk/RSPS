# Computation Audit

Classification: `server-r2-remaining-residual-runner`.

This is a high-core server runner output for the remaining closure-17
R2 q1-shard residual children. It is local computation evidence only
and needs a fresh Computation Auditor review before proof use.

It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_remaining_server_parallel.py --mode frequency-depth --direction all --workers 120 --max-depth 30 --constrained --output research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth30.md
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
selected frequency residual children: 4
directions: 
tasks checked: 4
max frequency depth: 30
selected-leaf constrained audit: enabled
workers: 120
```

## Counts

```text
selector_positive: 0
selected_leaf_frequency_positive: 0
selected_leaf_constrained_positive: 0
frequency_residual: 4
hurwitz_empty: 0
hurwitz_mixed: 0
closed_or_empty_children: 0
residual_children: 4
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
- `frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_mixed_q1_shard_closure_19.md:81; q1=[2768895/536870912,5537791/1073741824]; q2=[1605629/1073741824,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(2534803725950108226466608961794651714248832057792722501090812541158322313106023353007, 132922799578491587290380706028034457600000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-613258575188535490176605295351032431742129261880790743731131, 46768052394588893382517914646921056628989841375232000000000000000000000), index=(1, 1, 1, 1, 1, 1, 5), vertex='k2', row='hatF', slab=(Fraction(527619287, 1073741824), Fraction(65952411, 134217728)), depth=30, stats=(51, 20, 30, 30))
- `frequency054:row54:c11_C_H_111_q3L_h4H_q30_h41_q51_q51_q20_q10`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:269; q1=[2768895/536870912,5537791/1073741824]; q2=[802815/536870912,1605631/1073741824]; q3=[540671/536870912,4325371/4294967296]; q5=[278527/268435456,17/16384]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(417053934022472874506270595266603613092922968112351004074622995047613623229991521, 32451855365842672678315602057625600000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-7077738560017200924835286710950816987880994164558712471050803511, 1225996432692711086686677621720247346894991297746881740800000000000000000000), index=(1, 1, 1, 1, 1, 1, 5), vertex='k2', row='hatF', slab=(Fraction(65952397, 134217728), Fraction(527619177, 1073741824)), depth=30, stats=(48, 17, 30, 30))
- `frequency055:row76:c11_C_H_111_q3H_h4L_q31_h40_q51_q51_q21_q10`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:270; q1=[2768895/536870912,5537791/1073741824]; q2=[1605631/1073741824,49/32768]; q3=[4325375/4294967296,33/32768]; q5=[278527/268435456,17/16384]; h4=[3941/625000,322847/51200000]; H=CheckResult(ok=True, value=Fraction(363248724697674455559984358740408497114459072963498778966946172728645569, 30223145490365729367654400000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-35947486285094735343485557184816921663055078149035316995336635953, 1532495540865888858358347027150309183618739122183602176000000000000000000000), index=(1, 1, 1, 1, 1, 1, 5), vertex='k2', row='hatF', slab=(Fraction(131904791, 268435456), Fraction(527619165, 1073741824)), depth=30, stats=(49, 18, 30, 30))
- `frequency056:row134:c12_M_H_111_q3H_h4H_q31_h40_q51_q51_q20_q10`: `frequency_residual`; source=research_outputs/computation_first_sd14_transition_qbits_000x_r2_server_closure_q1_rows41_140.md:271; q1=[5537791/1073741824,11075583/2147483648]; q2=[1605631/1073741824,3211263/2147483648]; q3=[4325375/4294967296,33/32768]; q5=[278523/268435456,69631/67108864]; h4=[8071189/1280000000,3228477/512000000]; H=CheckResult(ok=True, value=Fraction(14040493430616290825271036326363929606330607446225788456742058885450547721510681499, 8507059173023461586584365185794205286400000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-72121555126601598426009158700214194312776597771293517437521829, 6129982163463555433433388108601236734474956488734408704000000000000000000), index=(1, 1, 1, 1, 1, 1, 5), vertex='k2', row='hatF', slab=(Fraction(263808347, 536870912), Fraction(527616695, 1073741824)), depth=30, stats=(50, 19, 30, 30))
```

## Hurwitz Empty Ledger

No `hurwitz_empty` child appears in this run.

## Hurwitz Mixed Ledger

No `hurwitz_mixed` child appears in this run.

SERVER_R2_REMAINING_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_remaining_frequency_depth30.md
