# Computation / Sketch Diagnostic

Classification: `partial-monotone-boundary-closure`.

This packet is a staged result for the R2 highest-corner monotone boundary
cell from
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_2.md`
and
`research_outputs/synthesis_first_sd14_transition_branch_queue_14.md`.

It is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Box

Variable order:

```text
alpha,q1,q2,q3,q5,h4
```

Combined R2 highest-corner box:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[5407/1048576,169/32768],
q2=[1567/1048576,49/32768],
q3=[1055/1048576,33/32768],
q5=[1087/1048576,17/16384],
h4=[3941/625000,2017799/320000000].
```

From the previous monotonicity certificate, the rows `k1,Delta4`,
`k3,Delta4`, and `k4,Delta4` are strictly positive on this combined box.
The only structural blocker is `k2,Delta4`, and it is strictly decreasing in
all six variables `alpha,q1,q2,q3,q5,h4` on the whole box.

The exact endpoint signs are:

```text
D(low endpoint) =
276102275415640564157755027209033867914069721980194255252199379824678360203185599/
75557863725914323419136000000000000000000000000000000000000000000000000000000000000
> 0.

D(high endpoint) =
-3484642693957250944204086308872691605685271779705281974235829350706793/
922337203685477580800000000000000000000000000000000000000000000000000000000
< 0.
```

Here `D` denotes the local substituted `k2,Delta4` polynomial.

## Exact Algebraic h-threshold Shape

For the `k2` vertex, write

```text
a1 = 25/4 + h1,
a2 = 15/2 - h2,
a3 = 15/2 - h3,
a4 = 25/4 + h4,
a5 = 5/4 + h5.
```

Then

```text
D = a1*a2*a3*a4 - a1*a2^2*a5 + a2*a3*a5
    - a1^2*a4^2 - a3^2*a4 + 2*a1*a4*a5 - a5^2.
```

Therefore, after fixing `alpha,q1,q2,q3,q5`, `D` is the quadratic

```text
D(h4) = -a1^2*z^2 + (a1*a2*a3 - a3^2 + 2*a1*a5)*z
        + (-a1*a2^2*a5 + a2*a3*a5 - a5^2),
z = 25/4 + h4.
```

Since the previous certificate gives `dD/dh4 < 0` throughout the box, this
quadratic has at most one relevant zero in the local `h4` interval.  The
monotone split is therefore:

```text
D > 0 side:      h4 < tau(alpha,q1,q2,q3,q5);
D <= 0 side:     h4 >= tau(alpha,q1,q2,q3,q5),
```

where `tau` is the unique local algebraic threshold when the zero lies inside
the interval.

At the high `alpha,q` corner, the threshold is isolated by exact rational
arithmetic as

```text
1219680773016050025919360682987/
193428131138340667952988160000000
<
tau_high
<
2439361546032100051838721365981/
386856262276681335905976320000000.
```

The lower endpoint has positive `D`, and the upper endpoint has negative `D`.
The bracket width is

```text
7/386856262276681335905976320000000.
```

At the low `alpha,q` corner, the threshold is isolated as

```text
1194760817248944647515145501/
188894659314785808547840000000
<
tau_low
<
4779043268995778590060584313/
755578637259143234191360000000.
```

This threshold lies above the present upper `h4` endpoint.  This explains the
geometry: the mixed sign is caused only near the high `alpha,q` corner, and the
zero surface enters the current `h4` slab very close to its lower face.

## Verified Low-h Positive h-slice

Let

```text
h_cut =
1219680773016050025919360682987/
193428131138340667952988160000000.
```

This is the rational lower isolating bound for the high-corner threshold.
Because `D` is decreasing in all variables, the box with

```text
h4=[3941/625000,h_cut]
```

has its worst `D` endpoint at the high `alpha,q` endpoint and at `h_cut`.
An exact Bernstein check verifies the Hurwitz-positive side:

```text
k2,Delta4 lower =
14832965256087991571104068521230145106774888685495709658623488031427924683018996231/
9807971461541688693493420973761978775159930381975053926400000000000000000000000000000000000000000000000000000000
> 0.
```

This slice occupies

```text
(h_cut - h4_low)/(h4_high - h4_low)
= 49901447015724999791613/604462909807314587353088
```

of the current `h4` interval.

However, the whole low-h positive slice did not pass the fixed `b_7299`
frequency replay as a single unsplit box.  The first persistent exact failure
at replay depth 24 was:

```text
selector b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
vertex k2,
u-slab=[8243983/16777216,515249/1048576],
index=(1,1,1,1,1,1,5),
lower =
-112441251298663256429888584772301779799441544365974826605419/
47890485652059026823698344598447161988085597568237568000000000000000
< 0.
```

Thus the exact h-threshold split is geometrically correct, but by itself it is
not yet a complete positive-selector certificate for the `D>0` side.

## Finite Rational Staircase Probe

The first non-blind staircase test split all four q variables
`q1,q2,q3,q5` once and kept `alpha,h4` unsplit.  It tested the 16 first-level
q children against:

```text
1. Hurwitz positivity via exact Bernstein `Delta4`;
2. fixed selector replay with b_7299 on the Hurwitz-positive children.
```

Result:

```text
15 of 16 first-level q children passed as positive with b_7299.
The only mixed child was HHHH.
```

The worst positive child margins observed in the exact-arithmetic replay were
small but positive.  Representative terminal margins from the run:

```text
HHHL:
  k2,Delta4 lower approximately 6.927694108360878e-05;
  b_7299 terminal lower approximately 2.3268814989122573e-05;
  terminal u-slab=[4025/8192,8051/16384], depth 14.

LHHH:
  k2,Delta4 lower approximately 3.5542092435426464e-04;
  b_7299 terminal lower approximately 4.329509550226165e-05;
  terminal u-slab=[503/1024,2013/4096], depth 12.

LHLL:
  k2,Delta4 lower approximately 1.17678846090568e-03;
  b_7299 terminal lower approximately 6.6584271087744136e-06;
  terminal u-slab=[503/1024,1007/2048], depth 11.
```

These positive-child values came from exact `Fraction` arithmetic in
`tools/rspr_bernstein.py`, but this interrupted packet did not dump every
exact numerator and denominator.  Before this becomes a formal finite
certificate, rerun the same 15-child replay with exact fraction output.

The remaining first-level q child is:

```text
HHHH:
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[10815/2097152,169/32768],
q2=[3135/2097152,49/32768],
q3=[2111/2097152,33/32768],
q5=[2175/2097152,17/16384],
h4=[3941/625000,2017799/320000000].
```

Its endpoint signs are still mixed:

```text
D(HHHH low endpoint) =
2209023920937522717044921185485256853830820054108747240254827465114288111894123359/
1208925819614629174706176000000000000000000000000000000000000000000000000000000000000
> 0.

D(HHHH high endpoint) =
-3484642693957250944204086308872691605685271779705281974235829350706793/
922337203685477580800000000000000000000000000000000000000000000000000000000
< 0.
```

## Route Assessment

### Feasible route A: exact algebraic h-threshold plus positive-side replay

The exact threshold formula is available and the global low-h slice up to
`h_cut` is rigorously Hurwitz-positive.  The obstruction is not the Hurwitz
side; it is that the entire positive side does not pass `b_7299` as one box.
This route needs either:

```text
1. a selector better adapted than b_7299 for the whole positive h-slice; or
2. a finite q/h staircase over the positive side, with exact replay margins
   dumped for every promoted rectangle.
```

### Feasible route B: finite rational staircase certificate

The first q-level staircase is promising: 15/16 children already pass
Hurwitz-positive plus `b_7299`, leaving only the high-high-high-high child.
This is not a q-only recursion because the next split should use the monotone
boundary surface inside `HHHH`, especially in `h4` and in the strongest
decreasing q directions, to separate:

```text
D > 0 positive-selector boxes,
D <= 0 Hurwitz-empty boxes,
one explicitly listed boundary sliver if necessary.
```

### Route not closed: whole-box b_7299 replay

The fixed selector `b_7299` fails on the full combined box and also on the
verified low-h positive slice when used without further q/h staircase.  It
should not be retried as a single whole-box certificate.

### Route not allowed here: blind q-only recursion

The monotonicity certificate explains why repeated q-only splitting leaves the
highest-q child.  Further work should split by a monotone boundary rule or by a
finite staircase tied to explicit endpoint inequalities, not by unstructured
q-only recursion.

## Minimal Remaining Boundary Obligation

The current minimal remaining obligation is local and explicit:

```text
Close the HHHH monotone boundary box:

alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[10815/2097152,169/32768],
q2=[3135/2097152,49/32768],
q3=[2111/2097152,33/32768],
q5=[2175/2097152,17/16384],
h4=[3941/625000,2017799/320000000],

using the already-certified strict decrease of k2,Delta4 in
alpha,q1,q2,q3,q5,h4.
```

Acceptable closure evidence for this remaining box is one of:

```text
1. an exact algebraic h-threshold split with rational isolating bounds, where
   the D<=0 side is certified Hurwitz-empty and the D>0 side is covered by
   exact positive selector replay;
2. a finite rational staircase certificate listing every promoted positive
   rectangle and every Hurwitz-empty rectangle with exact Bernstein margins;
3. if a sliver remains, a strictly smaller boundary obligation containing its
   exact rational coordinate bounds and endpoint signs.
```

The next computation should dump exact fractions for the 15 already-positive
first-level q children and then apply the same monotone-boundary method only to
the explicit `HHHH` child above.

PARTIAL_MONOTONE_BOUNDARY_CLOSURE_STAGED output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_1.md
