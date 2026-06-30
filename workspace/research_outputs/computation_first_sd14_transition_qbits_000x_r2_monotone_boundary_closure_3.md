# Computation / Sketch Diagnostic

Classification: `partial-monotone-boundary-closure`.

This packet continues
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_2.md`
on the smaller R2 `HHHH` monotone boundary child.  It uses a disjoint
staircase-slab cover of the non-`HHHH` part rather than listing all 15
first-level q children.  It is local first-SD14 transition-band evidence only.
It is not a global proof, not a counterexample, not a no-common-`P^5`
obstruction, and not branch exhaustion.

## Input Box

Variable order:

```text
alpha,q1,q2,q3,q5,h4
```

Input box:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[21631/4194304,169/32768],
q2=[6271/4194304,49/32768],
q3=[4223/4194304,33/32768],
q5=[4351/4194304,17/16384],
h4=[3941/625000,2017799/320000000].
```

The strict-decrease certificate for local `k2,Delta4` from the previous
packets remains in force on this subbox.  The non-k2 vertex `Delta4` lower
bounds are inherited from the containing box.

## Disjoint q-Staircase Slabs

Each q coordinate was split once:

```text
q1L=[21631/4194304,43263/8388608], q1H=[43263/8388608,169/32768]
q2L=[6271/4194304,12543/8388608],  q2H=[12543/8388608,49/32768]
q3L=[4223/4194304,8447/8388608],  q3H=[8447/8388608,33/32768]
q5L=[4351/4194304,8703/8388608],  q5H=[8703/8388608,17/16384]
```

The following four disjoint slabs cover all non-`HHHH` children:

```text
S1 = q1L, full q2,q3,q5;
S2 = q1H, q2L, full q3,q5;
S3 = q1H, q2H, q3L, full q5;
S4 = q1H, q2H, q3H, q5L.
```

All four slabs passed all-vertex Hurwitz positivity and compactified frequency
positivity with

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100.
```

Exact rows:

```text
S1 = q1L, full q2,q3,q5:
  H lower 4062260452277346735683985582449745156483974466219253742149763690341579917/47223664828696452136960000000000000000000000000000000000000000000000000000000
  H vertex k2, idx (4,2,2,2,2,2,0)
  F lower 1277810193868064440875083698155396729/309485009821345068724781056000000000000000
  F vertex k2, slab [4025/8192,2013/4096], depth 13, idx (1,1,1,1,1,1,2), stats (46,25,21,13)

S2 = q1H, q2L, full q3,q5:
  H lower 381562792755011935725522326362371914952157653688092306609435695582981839503/2417851639229258349412352000000000000000000000000000000000000000000000000000000
  H vertex k2, idx (4,2,2,2,2,2,0)
  F lower 32748108677715709423521025537752088023/967140655691703339764940800000000000000000
  F vertex k2, slab [4025/8192,2013/4096], depth 13, idx (1,1,1,1,1,1,2), stats (46,25,21,13)

S3 = q1H, q2H, q3L, full q5:
  H lower 169064569743719796569500678822633907982488769963626372213666270689293207/922337203685477580800000000000000000000000000000000000000000000000000000000
  H vertex k2, idx (4,2,2,2,2,2,0)
  F lower 343642139641033575174718389440599630383/7737125245533626718119526400000000000000000
  F vertex k2, slab [4025/8192,2013/4096], depth 13, idx (1,1,1,1,1,1,2), stats (46,25,21,13)

S4 = q1H, q2H, q3H, q5L:
  H lower 1368134966138619867548762102437801316739619881158939343501466176741724101/94447329657392904273920000000000000000000000000000000000000000000000000000000
  H vertex k2, idx (4,2,2,2,2,2,0)
  F lower 286273013317216752197688659579485088681/495176015714152109959649689600000000000000000
  F vertex k2, slab [4025/8192,8051/16384], depth 14, idx (1,1,1,1,1,1,4), stats (48,26,22,14)
```

## Remaining Child

The only unclosed child is the smaller monotone boundary box:

```text
HHHH:
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[43263/8388608,169/32768],
q2=[12543/8388608,49/32768],
q3=[8447/8388608,33/32768],
q5=[8703/8388608,17/16384],
h4=[3941/625000,2017799/320000000].
```

Its exact mixed rows are:

```text
k2,Delta4 empty upper =
226330323087959824376702047609853576723331969552165576883029671676075290693185679/495176015714152109959649689600000000000000000000000000000000000000000000000000000000
at idx (0,0,0,0,0,0,0) > 0.

all-vertex Hurwitz-positive blocker =
-3484642693957250944204086308872691605685271779705281974235829350706793/922337203685477580800000000000000000000000000000000000000000000000000000000
at k2, idx (4,2,2,2,2,2,0) < 0.
```

## Boundary Probe

A separate exact endpoint monotonicity probe tested dyadic h4 partitions after
successive all-high q refinements.  It showed why a pure q-staircase cannot be
the terminal argument: even after several q refinements, a rational h4 grid
still leaves mixed boxes around the algebraic `k2,Delta4=0` threshold surface.
For example, after eleven all-high q refinements, an h4 split into four pieces
has status counts

```text
positive=0, empty=3, mixed=1.
```

and an h4 split into sixteen pieces has

```text
positive=1, empty=12, mixed=3.
```

Thus the viable terminal R2 route is still an algebraic threshold certificate:
use the strict monotonicity of `k2,Delta4` to separate the `D<=0` side as
Hurwitz-empty, and prove compactified frequency positivity on the `D>0` side,
possibly by a finite staircase only for the selector-positive replay.

## Current Ledger

This packet promotes four exact positive disjoint q-staircase slabs with
`b_7299` and reduces the R2 monotone boundary obligation to the smaller HHHH
child above.  It also confirms that the next non-recursive step should target
the algebraic h-threshold surface, not another blind q-only replay.

PARTIAL_MONOTONE_BOUNDARY_CLOSURE_STAGED output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_3.md
