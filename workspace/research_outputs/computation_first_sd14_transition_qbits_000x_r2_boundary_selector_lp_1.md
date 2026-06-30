# Computation / Sketch Diagnostic

Classification: `single-box-selector-retuning-diagnostic`.

This packet follows
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_peel_3.md`.
It tests a small selector-retuning search on one adjacent hard-core frequency
residual.  It is local first-SD14 transition-band evidence only.  It is not a
global proof, not a counterexample, not a no-selector theorem, not a Farkas
certificate, and not branch exhaustion.

## Tested Residual

The tested child is the first neighbor of the single positive child from
peel 3:

```text
P11_q30_h40_q30_h41:
  alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
  q1=[1384447/268435456,2768895/536870912],
  q2=[401407/268435456,802815/536870912],
  q3=[34603007/34359738368,138412029/137438953472],
  q5=[69631/67108864,17/16384],
  h4=[516556523/81920000000,51655653/8192000000].
```

It is all-vertex Hurwitz-positive:

```text
H: vertex=k2, Delta4, idx (4,2,2,2,2,2,0),
  877479490239117223701017031359826508863504437604806650958341034623769635736875189/
  4056481920730334084789450257203200000000000000000000000000000000000000000000000000000000.
```

## Constant-Term Sweep

The base selector shape was

```text
s^5+7520s^4+10010s^3+10010s^2+7299s+b5.
```

Exact compactified-frequency replays with `max_depth=24` gave:

```text
b5=1/10000:
  fail, vertex=k2, slab=[8244031/16777216,128813/262144],
  idx=(1,1,1,1,1,1,5),
  lower =
    -55505988103575410036870196065266700335678857403/
     340282366920938463463374607431768211456000000000000000000.

b5=1/100000:
  fail on the same slab/index,
  lower =
    -166729687788316221877950259248528126955053717403/
     3402823669209384634633746074317682114560000000000000000000.

b5=1/1000000:
  fail on the same slab/index,
  lower =
    -1278966684635724340288750891081142393148802317403/
     34028236692093846346337460743176821145600000000000000000000.

b5=1/10000000:
  fail on the same slab/index,
  lower =
    -12401336653109805524396757209407285055086288317403/
     340282366920938463463374607431768211456000000000000000000000.

b5=1/100000000:
  fail on the same slab/index,
  lower =
    -123625036337850617365476820392668711674461148317403/
     3402823669209384634633746074317682114560000000000000000000000.

b5=0:
  strict replay fails at the origin zero row,
  vertex=k1, slab=[0,1/16777216],
  idx=(0,0,0,0,0,0,0), lower=0.
```

Thus reducing only the constant term does not close even this smaller
hard-core child; the same tradeoff from `boundary_wspr_2` persists locally.

## Single-Coordinate Coarse Retuning

A coarse one-coordinate scan was run around `b_0001`, changing one of
`(b1,b2,b3,b4)=(7520,10010,10010,7299)` by

```text
-200,-100,-50,-20,-10,10,20,50,100,200
```

with `b5=1/10000`.  These checks used exact arithmetic with
`max_depth=22`.  No shifted selector closed the tested box.  The best raw
lower value in this scan was:

```text
shift b1 by +10:
  selector = s^5+7530s^4+10010s^3+10010s^2+7299s+1/10000,
  fail, slab=[1030151/2097152,2060303/4194304],
  lower =
    -48162642754034859194955576845442223684049316849347034553/
     356811923176489970264571492362373784095686656000000000000000000.
```

The scan repeatedly moved the worst row between adjacent `k2` slabs near
`u ~= 0.491`, rather than creating a positive margin.

## Diagnostic Conclusion

This packet does not close any R2 boundary residual.  Its value is route-level:

```text
1. Constant-term reduction alone fails down to b5=1/100000000 and b5=0
   reintroduces the strict origin zero row.
2. Coarse one-coordinate shifts around b_0001 fail even on a single adjacent
   hard-core child.
3. The next selector route should use a genuine multi-parameter finite-support
   LP or active-row solve, not one-coordinate or b5-only tuning.
```

Restartable next step:

```text
Build a finite support from the 15 peel_3 hard-core residuals and the active
k2 slabs near u ~= 0.491, then solve/attempt a multi-parameter rational
retuning.  If that fails, use a Farkas certificate for that declared finite
support only.
```

SINGLE_BOX_SELECTOR_RETUNING_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_1.md
