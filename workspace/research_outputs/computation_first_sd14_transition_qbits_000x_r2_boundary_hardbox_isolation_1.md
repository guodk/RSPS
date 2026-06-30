# Computation / Sketch Diagnostic

Classification: `hard-box-isolation-diagnostic`.

This packet isolates the hardest R2 boundary child identified by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_selector_lp_2.md`:

```text
P11_q31_h41_q31_h41.
```

It splits this single box into a 4-by-4 grid in `q3` and `h4`.  It is local
first-SD14 transition-band evidence only.  It is not a global proof, not a
counterexample, not a no-selector theorem, and not branch exhaustion.

## Fixed Coordinates

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000],
q1=[1384447/268435456,2768895/536870912],
q2=[401407/268435456,802815/536870912],
q5=[69631/67108864,17/16384],
```

The isolated parent is:

```text
q3=[138412031/137438953472,33/32768],
h4=[516556537/81920000000,2017799/320000000].
```

The accepted selectors tested were:

```text
b_7299 = s^5+7520s^4+10010s^3+10010s^2+7299s+9/100,
b_001  = s^5+7520s^4+10010s^3+10010s^2+7299s+1/100,
b_0001 = s^5+7520s^4+10010s^3+10010s^2+7299s+1/10000.
```

## Result

All 16 children remain all-vertex `Delta4>0`; none is Hurwitz-empty and none
is `k2,Delta4` mixed.  All 16 children remain frequency-unclosed under the
three accepted selectors at `max_depth=24`.

```text
children checked: 16
selector-positive children: 0
Hurwitz-positive but frequency-unclosed children: 16
Hurwitz-empty children: 0
k2,Delta4 mixed children: 0
```

## Residual Summary

The worst rows remain in the same compactified frequency neighborhood near
`u ~= 0.491`.  Representative failures:

```text
lowest-q3/lowest-h4 child:
  q3=[138412031/137438953472,553648125/549755813888],
  h4=[516556537/81920000000,413245231/65536000000],
  selector=b_7299,
  slab=[8243991/16777216,1030499/2097152],
  lower =
    -455324786030766963545923611964245458077195518273089/
     89202980794122492566142873090593446023921664000000000000000.

highest-q3/highest-h4 child:
  q3=[553648127/549755813888,33/32768],
  h4=[2066226169/327680000000,2017799/320000000],
  selector=b_7299,
  slab=[4121995/8388608,8243991/16777216],
  lower =
    -122155733919039084524862137384634839024211820705917/
     22835963083295358096932575511191922182123945984000000000000.
```

Several children choose `b_001` as the least-bad tested selector, but still
fail with a negative Bernstein row.  No child is promoted.

## Diagnostic Conclusion

Uniform geometric isolation is not closing this hard box:

```text
peel_3 hard core: 1 positive out of 16 children.
hardbox_isolation_1 on P11_q31_h41_q31_h41: 0 positive out of 16 children.
```

This strongly suggests that the remaining R2 boundary hard core needs a
different certificate mechanism:

```text
1. bounded rational LP/Farkas on a declared finite support with
   selector-Hurwitz constraints;
2. an analytic active-row obstruction/retuning argument for the local hard
   box; or
3. a different weak-SPR-domain parameterization, rather than further uniform
   q3/h4 bisection.
```

HARDBOX_ISOLATION_DIAGNOSTIC output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_boundary_hardbox_isolation_1.md
