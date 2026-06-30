# Computation / Sketch Diagnostic

Classification: `threshold-route-negative-progress`.

This packet tests two non-recursive threshold routes for the current R2
monotone-boundary residual from
`research_outputs/synthesis_first_sd14_transition_branch_queue_17.md`.
It records exact blockers and redirects the next R2 step.  It is local
first-SD14 transition-band evidence only.  It is not a global proof, not a
counterexample, not a no-common-`P^5` obstruction, and not branch exhaustion.

## Input Box

Variable order:

```text
alpha,q1,q2,q3,q5,h4
```

Current R2 residual:

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[43263/8388608,169/32768],
q2=[12543/8388608,49/32768],
q3=[8447/8388608,33/32768],
q5=[8703/8388608,17/16384],
h4=[3941/625000,2017799/320000000].
```

The inherited facts are unchanged:

```text
k2,Delta4 is strictly decreasing in alpha,q1,q2,q3,q5,h4.
k1,k3,k4 have strict Delta4 lower bounds on the containing box.
The current k2,Delta4 endpoint signs remain mixed.
```

## Route 1: Whole-Box Frequency Positivity

The direct compactified-frequency replay with

```text
b_7299(s)=s^5+7520s^4+10010s^3+10010s^2+7299s+9/100
```

does not prove positivity on the whole mixed Hurwitz box.  The exact failure
persists under deeper `u`-subdivision:

```text
depth 14:
  vertex k2, slab [4025/8192,8051/16384],
  idx (1,1,1,1,1,1,4),
  lower =
  -6755903023069395029248921492147734617/967140655691703339764940800000000000000000.

depth 16:
  vertex k2, slab [16101/32768,32203/65536],
  idx (1,1,1,1,1,1,5),
  lower =
  -543710899269198911729511963685212006223/396140812571321687967719751680000000000000000.

depth 18:
  vertex k2, slab [128811/262144,32203/65536],
  idx (1,1,1,1,1,1,5),
  lower =
  -543710899269198911729511963685212006223/396140812571321687967719751680000000000000000.

depth 20:
  vertex k2, slab [128811/262144,515245/1048576],
  idx (1,1,1,1,1,1,5),
  lower =
  -169163451783344793140592504975448881554652073/415383748682786210282439706337607680000000000000000.

depth 22:
  vertex k2, slab [128811/262144,2060977/4194304],
  idx (1,1,1,1,1,1,5),
  lower =
  -32501633946093060707277779760430913201109432397/425352958651173079329218259289710264320000000000000000.

depth 24:
  vertex k2, slab [8243905/16777216,4121953/8388608],
  idx (1,1,1,1,1,1,5),
  lower =
  -387444029779938261983294502252802607268511821/21778071482940061661655974875633165533184000000000000.
```

Thus the current mixed box cannot be closed by the whole-box `b_7299`
frequency replay.

## Route 2: Linear-in-h4 Threshold Test

For fixed `alpha,q1,q2,q3,q5,u`, each frequency row is linear in `h4`:

```text
F(h4)=A h4+B.
```

For the `k2,Delta4` row, write

```text
D(h4)=C h4^2+E h4+G.
```

If `F(h_low)>0` and `A>=0`, then the whole positive side of the monotone
threshold is safe.  If `F(h_low)>0` and `A<0`, the sufficient algebraic test is

```text
P := A^2 D(-B/A) = C B^2 - E A B + G A^2 < 0,
```

which places the zero of `F` beyond the local `D=0` threshold.

The exact polynomial degrees after substituting the current q-box and keeping
only `u` subdivision are:

```text
A:     (0,0,0,0,0,0,5)
F_low: (1,1,1,1,1,0,5)
P:     (4,4,2,3,2,0,10)
```

The cached Bernstein replay produced partial progress but did not close all
frequency slabs.  By depth 8, several slabs were certified by either `A>=0`
or `A<0` plus `P<0`, but four unresolved path families remained.  The
persistent high-frequency family is caused by endpoint degeneracy near
`u=1`, where the compactified frequency row itself tends to the leading
coefficient `1` while the `h4` coefficient `A` changes sign or vanishes.  This
prevents the simple dichotomy `A>=0` versus `A<0` from closing the endpoint.

Representative unresolved high-frequency rows:

```text
path HHHHHHHH, u=[255/256,1], vertex k1:
  F(h_low) lower = 1,
  F(h_low) upper =
  6363815583666262848050817836293944309/92233720368547758080000000000000000,
  A lower = -1/655360,
  A upper = 316228815/549755813888.

path HHHHHHHH, u=[255/256,1], vertex k2:
  F(h_low) lower = 1,
  F(h_low) upper =
  3333010359564300637381137593874012453/23058430092136939520000000000000000,
  A lower = -316228815/549755813888,
  A upper = 1/655360.

path HHHHHHHH, u=[255/256,1], vertex k3:
  F(h_low) lower = 1,
  F(h_low) upper =
  52349193669244954074458809382164677/360287970189639680000000000000000,
  A lower = -1/655360,
  A upper = 316228815/549755813888.
```

There is also a low/mid-frequency obstruction inherited from the whole-box
frequency replay.  Therefore this simple threshold proof is not yet a complete
certificate.

## Consequence

The next R2 step should not retry either of the following as a terminal route:

```text
1. whole-box b_7299 frequency replay on the current HHHH box;
2. the unsplit A-sign/P<0 threshold test on the full frequency interval.
```

The viable local route is a finite q/h staircase tied to the monotone
threshold:

```text
1. use endpoint monotonicity of k2,Delta4 to certify D>0 boxes and D<=0 boxes;
2. run b_7299 frequency replay only on certified D>0 boxes;
3. in the remaining mixed threshold band, split q and h4 together rather than
   repeating q-only HHHH recursion indefinitely;
4. handle the compactified high-frequency endpoint u=1 by the explicit leading
   coefficient row instead of by A-sign splitting.
```

THRESHOLD_ROUTE_NEGATIVE_PROGRESS output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_threshold_1.md
