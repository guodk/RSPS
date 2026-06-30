# Computation / Sketch Diagnostic

Classification: `partial-boundary-peeling-progress`.

This packet continues the R2 frequency-boundary residual from
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_wspr_2.md`
by splitting the closed residual once in `q3` and once in `h4`.  It is local
first-SD14 transition-band evidence only.  It is not a global proof, not a
counterexample, not a no-selector result, and not branch exhaustion.

## Input Residual

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q3=[17301503/17179869184,33/32768],
q5=[69631/67108864,17/16384],
h4=[64569561/10240000000,2017799/320000000].
```

Checks used `tools/rspr_bernstein.py` with exact `Fraction` arithmetic.
The selectors tested were `b_7299`, `b_001`, and `b_0001`:

```text
b_7299 = s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
b_001  = s^5+7520s^4+10010s^3+10010s^2+7299s+1/100,
b_0001 = s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.
```

## Split

```text
q3_0=[17301503/17179869184,34603007/34359738368],
q3_1=[34603007/34359738368,33/32768],

h4_0=[64569561/10240000000,129139129/20480000000],
h4_1=[129139129/20480000000,2017799/320000000].
```

## Result

The 2-by-2 split produced:

```text
selector-positive children: 1
Hurwitz-positive but frequency-unclosed children: 3
Hurwitz-empty children: 0
k2,Delta4 mixed children: 0
```

All four children remain all-vertex `Delta4>0`.  Thus this is a pure
frequency-boundary peel, not a Hurwitz-boundary peel.

## Promoted Positive Child

```text
q3_0/h4_0: selector=b_001
  q3=[17301503/17179869184,34603007/34359738368],
  h4=[64569561/10240000000,129139129/20480000000].
  H: vertex=k2, Delta4, idx (4,2,2,2,2,2,0),
    1054303094528043076162373936988259259806327285030080466744888935633400495501562689/4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
  F: vertex=k2, idx (1,1,1,1,1,1,2),
    slab [128813/262144,515253/1048576],
    depth 20, stats (60,32,28,20),
    10288749998114097513339619731699122191552706943/13611294676837538538534984297270728458240000000000000000.
```

The same child failed under `b_7299` at depth 24 but passed under `b_001`.

## Remaining Frequency Residuals

The following three children are Hurwitz-positive but frequency-unclosed under
the three accepted selectors at `max_depth=24`.

```text
q3_0/h4_1:
  q3=[17301503/17179869184,34603007/34359738368],
  h4=[129139129/20480000000,2017799/320000000].
  H: vertex=k2, Delta4, idx (4,2,2,2,2,2,0),
    793292541536990796000156473568548580233243144329287079821283644524924564294062689/4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
  Best displayed failure among tested selectors:
    selector=b_7299,
    vertex=k2, idx (1,1,1,1,1,1,5),
    slab [1030499/2097152,8243993/16777216],
    depth 24, stats (39,14,24,24),
    lower =
      -2540891854031359688162127743290043790072845056587135621/913438523331814323877303020447676887284957839360000000000000000.

q3_1/h4_0:
  q3=[34603007/34359738368,33/32768],
  h4=[64569561/10240000000,129139129/20480000000].
  H: vertex=k2, Delta4, idx (4,2,2,2,2,2,0),
    869029783339471952651494270020254145067998047801489460709583941427636290854062689/4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
  Best displayed failure among tested selectors:
    selector=b_7299,
    vertex=k2, idx (1,1,1,1,1,1,5),
    slab [8243993/16777216,4121997/8388608],
    depth 24, stats (40,15,24,24),
    lower =
      -1271174135393137891606424150220032995238323787135151/446014903970612462830714365452967230119608320000000000000000.

q3_1/h4_1:
  q3=[34603007/34359738368,33/32768],
  h4=[129139129/20480000000,2017799/320000000].
  H: vertex=k2, Delta4, idx (4,2,2,2,2,2,0),
    608019230338762004886005834425292897547706810558413142314078781301945615654062689/4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
  Best displayed failure among tested selectors:
    selector=b_7299,
    vertex=k2, idx (1,1,1,1,1,1,5),
    slab [4121995/8388608,8243991/16777216],
    depth 24, stats (40,15,24,24),
    lower =
      -122155733919039084524862137384634839024211820705917/22835963083295358096932575511191922182123945984000000000000.
```

## Diagnostic Conclusion

The R2 boundary residual is not an indivisible blocker.  A first q3/h4 peel
certifies the low-q3/low-h4 strip strictly with the accepted selector `b_001`.
The remaining obstruction is concentrated in the three children touching the
upper `q3` or upper `h4` side, consistent with the active-row ledger from
`boundary_wspr_2`.

Restartable next step:

```text
Continue q3/h4 peeling on the three frequency residuals above, carrying the
closed upper endpoint active-row ledger.  Do not use the b5=0 weak candidate
as a certificate for the closed box.
```

PARTIAL_BOUNDARY_PEEL output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_1.md
