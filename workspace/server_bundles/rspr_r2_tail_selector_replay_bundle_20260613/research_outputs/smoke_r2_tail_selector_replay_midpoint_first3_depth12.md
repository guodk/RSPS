# Computation Audit

Classification: `server-r2-tail-selector-replay`.

This is a high-core replay runner output for the latest R2 q2-side1
frequency-tail endpoint-witness universe. It tests rationalized
candidate selectors from the endpoint sidecar by full local
`frequency_positive` replay on the 4096 recorded parent boxes.

It is local computation evidence only and needs a fresh Computation
Auditor review before proof use. It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, not full R2 closure,
and not branch exhaustion.

## Reproducer

```text
PYTHONDONTWRITEBYTECODE=1 python3 research_outputs/run_r2_tail_selector_replay_server_parallel.py --selector-set midpoint --workers 2 --max-depth 12 --check-hurwitz --progress-every 1 --rows research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl --summary research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json --output research_outputs/smoke_r2_tail_selector_replay_midpoint_first3_depth12.md
```

## Inputs

- rows JSONL: `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_rows.jsonl`
  - sha256: `fcee8b88083b7235a5697bb99c49a0886136d757f6dc4deaefd2fa37b6d068c9`
- summary JSON: `research_outputs/computation_first_sd14_transition_qbits_000x_r2_tail_endpoint_witness_selector_synthesis_sidecar_1_summary.json`
  - sha256: `2b0081eff8c5f68ceaf696878d25dbb159784408b16e770b9020a0e0ea84183c`

## Finite Universe

```text
rows loaded: 3
declared universe: depth42 q2 side-1 frequency_residual rows from endpoint sidecar
selector set: midpoint
selectors tested: r2_boundary_new_p5_active_midpoint,r2_mixed_d_1_50000_p5_active_midpoint
tasks checked: 3
max frequency depth: 12
recomputed Hurwitz Delta4: 1
workers: 2
```

## Counts

```text
selector_positive: 0
frequency_residual: 3
hurwitz_recompute_failures: 0
closed_children: 0
residual_children: 3
```

## Selected Selector Counts

```text
r2_mixed_d_1_50000_p5_active_midpoint: 3
```

## Per-Selector Replay Counts

```text
r2_boundary_new_p5_active_midpoint: ok=0 fail=3
r2_mixed_d_1_50000_p5_active_midpoint: ok=0 fail=3
```

## Source Family Counts

```text
tail01:frequency001: 3
```

## Prior Selector Counts

```text
r2_mixed_d_1_50000: 3
```

## First Failure By Candidate Selector

### `r2_boundary_new_p5_active_midpoint`

```text
serial=1
report_line=16483
source_base_family=tail01:frequency001
value=-2258461487055360623301107984978122176406410139767999966362432762409945234971312054893556044971027385901822707825309804767259927/22649704858260108060034812152574690582433900349965996547740710872544509023065645648533946702429647944092179496960000000000000000000
stats=(22, 9, 12, 12)
```

### `r2_mixed_d_1_50000_p5_active_midpoint`

```text
serial=1
report_line=16483
source_base_family=tail01:frequency001
value=-4246693996680912081127227218232307674804197675539007209706056136095716442038864519834633334584388964210668651667891593269821/42657457609412172040444189353829521126213608995261591757596832415132383198031504884777159279025994089176760320000000000000000000
stats=(22, 9, 12, 12)
```

## Selector Positive Ledger

No `selector_positive` row appears in this run.

## Frequency Residual Ledger

```text
- `row0001:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16014_of_16384`: `frequency_residual`; selected=r2_mixed_d_1_50000_p5_active_midpoint; selector_ok=r2_boundary_new_p5_active_midpoint:0,r2_mixed_d_1_50000_p5_active_midpoint:0; source_line=16483; report_line=16483; source_base_family=tail01:frequency001; prior_selector=r2_mixed_d_1_50000; prior_B_stats=(67, 24, 42, 42); q1=[90731167559/17592186044416,181462335119/35184372088832]; q2=[12845039/8589934592,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(117470959919197515949849345900995887572927583560733988202638875620525315368302478401201727, 4355614296588012332331194975126633106636800000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-4246693996680912081127227218232307674804197675539007209706056136095716442038864519834633334584388964210668651667891593269821, 42657457609412172040444189353829521126213608995261591757596832415132383198031504884777159279025994089176760320000000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(503, 1024), Fraction(2013, 4096)), depth=12, stats=(22, 9, 12, 12))
- `row0002:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16015_of_16384`: `frequency_residual`; selected=r2_mixed_d_1_50000_p5_active_midpoint; selector_ok=r2_boundary_new_p5_active_midpoint:0,r2_mixed_d_1_50000_p5_active_midpoint:0; source_line=16489; report_line=16489; source_base_family=tail01:frequency001; prior_selector=r2_mixed_d_1_50000; prior_B_stats=(68, 25, 42, 42); q1=[181462335119/35184372088832,11341395945/2199023255552]; q2=[12845039/8589934592,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(7336106656293508712520488828274097550438623903456389402081632347485303571790238859226553, 272225893536750770770699685945414569164800000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-265418398438113784434993217050143020243566680410336327541455563124195154089324028977847133935976892927586299573047345878443, 2666091100588260752527761834614345070388350562203849484849802025945773949876969055298572454939124630573547520000000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(503, 1024), Fraction(2013, 4096)), depth=12, stats=(22, 9, 12, 12))
- `row0003:tail01:frequency001:c10_C_H_101_q3H_h4H_q31_h41_q51_q50_q21_q10:q1leaf16016_of_16384`: `frequency_residual`; selected=r2_mixed_d_1_50000_p5_active_midpoint; selector_ok=r2_boundary_new_p5_active_midpoint:0,r2_mixed_d_1_50000_p5_active_midpoint:0; source_line=16495; report_line=16495; source_base_family=tail01:frequency001; prior_selector=r2_mixed_d_1_50000; prior_B_stats=(68, 25, 42, 42); q1=[11341395945/2199023255552,181462335121/35184372088832]; q2=[12845039/8589934592,802815/536870912]; q3=[2162687/2147483648,33/32768]; q5=[139263/134217728,278527/268435456]; h4=[8071189/1280000000,2017799/320000000]; H=CheckResult(ok=True, value=Fraction(117284453082194759074106468205812118420695105471368253631329269900120057578585165094047969, 4355614296588012332331194975126633106636800000000000000000000000000000000000000000000000000000000), index=(4, 2, 2, 2, 2, 2, 0), vertex='k2', row='Delta4', slab=None, depth=None, stats=None); B=CheckResult(ok=False, value=Fraction(-849338950667745804158511145474453794597987219518351054324104376775705697763900881491294990273374321894418586933924694968071, 8531491521882434408088837870765904225242721799052318351519366483026476639606300976955431855805198817835352064000000000000000000), index=(1, 1, 1, 1, 1, 1, 3), vertex='k2', row='hatF', slab=(Fraction(503, 1024), Fraction(2013, 4096)), depth=12, stats=(22, 9, 12, 12))
```

SERVER_R2_TAIL_SELECTOR_REPLAY_DONE output=research_outputs/smoke_r2_tail_selector_replay_midpoint_first3_depth12.md
