# Computation Diagnostic

Classification: `local-monotonicity-certificate`.

This packet strengthens
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_1.md`
for the R2 highest-corner residual.  It records an exact Bernstein
monotonicity certificate for the local `k2,Delta4` row.  It is local
first-SD14 transition-band evidence only.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Box

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[5407/1048576,169/32768],
q2=[1567/1048576,49/32768],
q3=[1055/1048576,33/32768],
q5=[1087/1048576,17/16384],
h4=[3941/625000,2017799/320000000].
```

This combines the two h slices `hL` and `hH` from split 5.

## Non-`k2` Vertices Are Already Strictly Positive

On the combined box above, the exact Bernstein lower rows for the other three
vertices are positive:

```text
k1 lower =
2634387682702620911159546426611918565746002962608086567795457260315829540512598117129/2361183241434822606848000000000000000000000000000000000000000000000000000000000000.

k3 lower =
306738082858108595690411301142310080073386028852720673825071689764170649293207/922337203685477580800000000000000000000000000000000000000000000000000000000.

k4 lower =
34840507927277109728850558295971397579603666800795898978413918277543031865263769/59029581035870565171200000000000000000000000000000000000000000000000000000000.
```

Thus the structural blocker on this combined box is only `k2,Delta4`.

## `k2,Delta4` Monotonicity

For the local substituted `k2,Delta4` polynomial, exact Bernstein bounds for
the partial derivatives on the combined box give strictly negative upper
bounds in every variable:

```text
d/dalpha upper =
-468119517299083527631047872723333058946059314077340722391546177369/576460752303423488000000000000000000000000000000000000000000000.

d/dq1 upper =
-54280411811610447474004782656450258482085253855455961966792311024651921863437471/72057594037927936000000000000000000000000000000000000000000000000000000000000.

d/dq2 upper =
-19534856539305714691927153227282926197476153552585849391611237960296560515873/14411518807585587200000000000000000000000000000000000000000000000000000000.

d/dq3 upper =
-269607819869679234493149881415587148792566527247600432754389379/171798691840000000000000000000000000000000000000000000000000.

d/dq5 upper =
-275993720204299080714519081887170975318564432788389322962896378091859709551/1801439850948198400000000000000000000000000000000000000000000000000000000.

d/dh4 upper =
-27129892534671389411677430731974590530787917754594583602262882857/144115188075855872000000000000000000000000000000000000000000000.
```

Therefore `k2,Delta4` is strictly decreasing in
`alpha,q1,q2,q3,q5,h4` on this whole R2 highest-corner box.

## Endpoint Bounds

The `k2,Delta4` Bernstein extrema on the combined box are:

```text
lower at high endpoint row (4,2,2,2,2,2,0) =
-3484642693957250944204086308872691605685271779705281974235829350706793/922337203685477580800000000000000000000000000000000000000000000000000000000.

upper at low endpoint row (0,0,0,0,0,0,0) =
276102275415640564157755027209033867914069721980194255252199379824678360203185599/75557863725914323419136000000000000000000000000000000000000000000000000000000000000.
```

This confirms the mixed row is exactly a monotone sign-boundary problem: the
low endpoint is positive and the high endpoint is negative.

## Consequence

The R2 highest-corner residual should now be treated as a local monotone
boundary cell:

```text
positive side:
  boxes whose high endpoint has k2,Delta4>0;

Hurwitz-empty side:
  boxes whose low endpoint has k2,Delta4<=0;

boundary side:
  a codimension-one monotone sign surface, not a selector or frequency
  failure.
```

This explains the observed q-only recurrence: a q-only split repeatedly
certifies the low side and leaves the highest-q child.  A finite closure should
use the monotone boundary directly, for example by an algebraic h-threshold or
by a finite staircase certificate with an explicit residual-boundary ledger.

## Next Obligation

The next packet should not simply repeat q-only splitting.  It should produce
one of:

```text
1. an exact local algebraic boundary split for k2,Delta4=0, with the
   k2,Delta4<=0 side marked Hurwitz-empty and the k2,Delta4>0 side passed to
   b_7299 frequency replay;
2. a finite rational staircase certificate using the monotonicity theorem,
   with every remaining boundary sliver explicitly listed;
3. a proof that the monotone boundary sliver is assigned to the excluded
   Hurwitz boundary bookkeeping of this local leaf.
```

MONOTONICITY_CERTIFICATE_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_highcorner_boundary_2.md
