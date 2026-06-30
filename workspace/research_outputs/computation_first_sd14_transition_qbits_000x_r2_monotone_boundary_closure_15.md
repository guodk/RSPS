# Computation / Sketch Diagnostic

Classification: `conditional-three-vertex-closure-diagnostic`.

This packet continues the unique R2 mixed frequency residual left by
`research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_14.md`.
It is local first-SD14 transition-band evidence only.  It is not a global
proof, not a counterexample, not a no-common-`P^5` obstruction, and not branch
exhaustion.

## Residual Box

```text
alpha=[23522739980647/500000000000000,9409095992259/200000000000000]
q1=[5537791/1073741824,169/32768]
q2=[1605631/1073741824,49/32768]
q3=[2162687/2147483648,4325375/4294967296]
q5=[34815/33554432,139261/134217728]
h4=[3228477/512000000,2017799/320000000]
```

Closure 14 classified this box as all-vertex Hurwitz-positive but frequency
unclosed under the current selector set.  The first failing row was always a
high-side `k2` row near `u ~= 0.491`.

## Four-Vertex Selector Status

The following local scripts were run:

```text
research_outputs/run_r2_closure15_selector_search_1.py
research_outputs/run_r2_closure15_selector_search_2.py
research_outputs/run_r2_closure15_selector_search_3.py
research_outputs/run_r2_closure15_corner_probe_1.py
research_outputs/run_r2_closure15_vertex_selector_probe_1.py
research_outputs/run_r2_closure15_wspr_lift_search_1.py
research_outputs/run_r2_closure15_lift_only_search_1.py
```

The four-vertex status is still open:

```text
existing selectors: fail to depth 32 on the same k2 high-side row;
finite-support projected selectors: no exact replayed selector found;
local vertex selectors: k3/k4 selector polynomials are Hurwitz but fail on k2;
WSPR/lift route: corrected quintic Hurwitz checks pass for several lift
  candidates, but exact frequency replay still fails on the same k2 high-side
  slab.
```

During this packet I also found that the helper
`selector_hurwitz_side` in `run_r2_monotone_boundary_closure_13.py` uses a
different quintic `Delta4` formula from `tools/rspr_bernstein.py`.  For the
new lift-only search I used the direct Hurwitz determinant formula consistent
with `RSPRContext.delta4`:

```text
Delta2 = a1*a2-a3
Delta3 = a1*a2*a3-a3^2-a1^2*a4+a1*a5
Delta4 =
  a1*a2*a3*a4
  - a1*a2^2*a5
  + a2*a3*a5
  - a1^2*a4^2
  - a3^2*a4
  + 2*a1*a4*a5
  - a5^2.
```

This correction does not close the four-vertex residual: the corrected lift
search still returns exact `hatF` failures on `k2`.

## Three-Vertex Replay

The exact replay helper is:

```text
research_outputs/run_r2_closure15_three_vertex_replay_1.py
```

It tested the same residual box and the accepted selector list

```text
b_7299, b_001, b_0001, r2_boundary_new, r2_mixed_d_1_50000.
```

Result:

```text
omit_k1: all tested selectors fail; first failures are k2.
omit_k2: all tested selectors pass on {k1,k3,k4}.
omit_k3: all tested selectors fail; first failures are k2.
omit_k4: all tested selectors fail; first failures are k2.
```

The strongest replay row is the `omit_k2` result.  With `b_7299`, the
three-vertex check on `{k1,k3,k4}` passes exactly:

```text
b_7299 True
worst accepted lower =
169651915951518624717423/2684354560000000000000000
vertex k1, slab [0,1], depth 0,
stats=(19,11,8,5).
```

The same `omit_k2` pass holds for all five tested selectors.  For example,
`r2_mixed_d_1_50000` has worst accepted lower

```text
8501276358543481786659479577/134217728000000000000000000000
```

on the three vertices `{k1,k3,k4}`.

## Consequence

Unconditional four-vertex R2 closure 15 is not achieved by this packet.

However, if the external/expert three-vertex theorem applies to this local
R2 residual with the omitted special vertex identified as local `k2`, then
the unique closure-14 R2 frequency residual is closed by this packet.  Under
that conditional bridge, the R2 mixed ledger becomes:

```text
adopted R2 mixed positives: 89
remaining R2 mixed frequency residuals: 0
remaining R2 k2,Delta4 mixed residuals: 65
```

This is exactly the local pattern suggested by the experiments: the only
non-closing vertex in this residual is local `k2`; removing any other vertex
does not help.

## Restartable Next Step

There are two distinct next obligations:

```text
1. Source/definition bridge:
   prove or cite the three-vertex reduction and identify the special vertex
   for this local R2 chart as local k2.  If this bridge is accepted, closure 15
   should be adopted as a conditional-positive-to-positive promotion.

2. Computation continuation:
   continue closure 16 on the 65 k2,Delta4 mixed residuals.  This does not
   depend on the closure-15 source bridge.
```

R2_MONOTONE_BOUNDARY_CLOSURE_15_DONE output=research_outputs/computation_first_sd14_transition_qbits_000x_r2_monotone_boundary_closure_15.md
