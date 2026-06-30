# Computation Audit

Classification: `r3a-lllh-batch9-parent1-q1-peel`.

This packet peels the two `k2,Delta4` mixed children left by the first
batch-9 parent after the frequency replay closed the other 14 children.
Each mixed child is split once in q1 and classified with the usual
`b_7299` selector when Hurwitz-positive.

It is local first-SD14 transition-band evidence only.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r3a_lllh_batch9_parent1_q1_peel_1.py
```

## Counts

```text
input mixed children: 2
q1 children checked: 4
selector-positive children: 2
frequency residual children: 0
Hurwitz-empty children: 0
k2,Delta4 mixed children: 2
```

## Ledger

```text
- HHHL_q10: selector_positive; q1=[21565/4194304,43131/8388608]; q2=[6205/4194304,3103/2097152]; q3=[4159/4194304,65/65536]; q5=[263/262144,4209/4194304]; h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]; B=CheckResult(ok=True, value=Fraction(44264993021082374670755143395879923, 9671406556917033397649408000000000000000), index=(1, 1, 1, 1, 1, 1, 2), vertex='k2', row='hatF', slab=(Fraction(4025, 8192), Fraction(2013, 4096)), depth=13, stats=(46, 25, 21, 13))
- HHHL_q11: hurwitz_mixed; q1=[43131/8388608,10783/2097152]; q2=[6205/4194304,3103/2097152]; q3=[4159/4194304,65/65536]; q5=[263/262144,4209/4194304]; h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]; B=CheckResult(ok=False, value=Fraction(4861090476668754870166906653807664531180564700600915889752003146694009412096881559, 83076749736557242056487941267521536000000000000000000000000000000000000000000000000), index=(0, 0, 0, 0, 0, 0, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None)
- HHHH_q10: selector_positive; q1=[21565/4194304,43131/8388608]; q2=[6205/4194304,3103/2097152]; q3=[4159/4194304,65/65536]; q5=[4209/4194304,2105/2097152]; h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]; B=CheckResult(ok=True, value=Fraction(2402267177205044296835739195011983533, 154742504910672534362390528000000000000000), index=(1, 1, 1, 1, 1, 1, 4), vertex='k2', row='hatF', slab=(Fraction(4025, 8192), Fraction(8051, 16384)), depth=14, stats=(48, 26, 22, 14))
- HHHH_q11: hurwitz_mixed; q1=[43131/8388608,10783/2097152]; q2=[6205/4194304,3103/2097152]; q3=[4159/4194304,65/65536]; q5=[4209/4194304,2105/2097152]; h4=[69603195299230093/10995116277760000000,71262362730359/10737418240000000]; B=CheckResult(ok=False, value=Fraction(971611159861089532902316595559180876917985196952028536916657884229551233269916651, 16615349947311448411297588253504307200000000000000000000000000000000000000000000000), index=(0, 0, 0, 0, 0, 0, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None)
```

## Carry Forward

For the first batch-9 parent, the current local state is:

```text
14 original seventh-level children certified positive by frequency replay,
2 q1-peel children certified positive,
0 q1-peel frequency residuals,
2 q1-peel k2,Delta4 mixed residuals.
```

R3A_LLLH_BATCH9_PARENT1_Q1_PEEL_1_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r3a_lllh_batch9_parent1_q1_peel_1.md
