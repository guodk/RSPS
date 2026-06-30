# Computation Audit

## Inputs Read
- `prompts/computation_auditor.md`
- `memory.md`
- `problem_5th_interval_family.md`
- `STATUS.md`
- `sketch/target_contract.md`
- `routes/routh_bnd24_adaptive_p5_after_fixed_selector_failure_1.md`
- `routes/routh_bnd24_47_1000_corner_frequency_replay_1.md`
- `routes/routh_bnd24_47_1000_frequency_refinement_1.md`
- `routes/routh_bnd24_next_shell_after_23_500_certificate_1.md`
- `routes/routh_bnd24_next_shell_after_9_200_certificate_1.md`
- `routes/routh_bnd24_residual_outside_height_window_certificate_1.md`
- `routes/routh_boundary_sector_leaf_certification_batch_2.md`
- `routes/computation_spr5_encoding_1.md`
- `routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`

No subagents were spawned. No proof, status, sketch, route, or log file was edited. The active sandbox does not permit writing under `/home/gdk/guodk/RSPR/workspace/routes`, so this artifact is returned for mechanical placement.

## Finite Universe

Certified adaptive residual shell:
```text
r = 1/4,
931/20000 <= h_j <= 47/1000,  j=1,...,5.
```

Normalized replay coordinates:
```text
h_j = 931/20000 + (9/20000) x_j = (931+9 x_j)/20000,
0 <= x_j <= 1.
```

Endpoints:
```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5).
```

At the lower shell face:
```text
l=(74069/20000,149069/20000,149069/20000,74069/20000,14069/20000),
u=(125931/20000,250931/20000,250931/20000,125931/20000,25931/20000).
```

At the upper shell face:
```text
l=(3703/1000,7453/1000,7453/1000,3703/1000,703/1000),
u=(6297/1000,12547/1000,12547/1000,6297/1000,1297/1000).
```

Accepted Kharitonov vertices:
```text
k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Adaptive exact `P^5` selector:
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+8.
```

Boundary cases included: all shell faces, the shared lower boundary `h_j=931/20000`, the upper boundary `h_j=47/1000`, `t=0`, and compactified infinity. The current certificate includes the lower boundary; if a disjoint coverage ledger is required, overlap priority assigns that lower face first to the prior fixed-selector packet through `931/20000`.

## Exhaustiveness

For fixed `b`, the compactified polynomial
```text
hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)
```
is affine in the five height variables for each accepted vertex. Therefore positivity on the height box follows from the 32 height corners once each corner has exact univariate Bernstein positivity on the listed `u`-slabs.

No symmetry or quotient reduction was used except `omega -> t=omega^2` and `u=t/(1+t)`. Missing cases are NONE for the declared residual shell. Missing cases remain outside this local all-large `r=1/4` `BND_(2,4)` chart, outside the certified height range, in other top-level leaves, and in the global 46-leaf atlas.

## Evidence

### Selected Leaf

Let `Delta_0=1` and
```text
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i).
```

Tensor-Bernstein lower bounds for earlier priority tests:
```text
k1 S1,...,S5:
3203/500,
641227493/10000000,
144143715856563/200000000000,
7347235937492307153/4000000000000000,
449541937450816749/1000000000000000

k2 S1,S2,S3:
115931/10000,
726529243/10000000,
659374217/10000000
```

Selected slot:
```text
S_24(k2) tensor-Bernstein coefficient range:
[-26309634568681/500000000000,
 -4141938336041391121/80000000000000000].
```

Thus all earlier priority tests are not LOW, while the first LOW slot is exactly `(2,4)`. The shell is placed in selected leaf `BND_(2,4)`.

### Hurwitz

Exact tensor-Bernstein lower bounds for `Delta1,...,Delta5`:

| vertex | lower bounds |
|---|---:|
| `k1` | `3703/1000, 678257493/20000000, 150926380786563/400000000000, 8856531092734137153/8000000000000000, 1556788088807508249/2000000000000000` |
| `k2` | `125931/20000, 789494743/20000000, 1054159627/20000000, 45772931319/1000000000000, 59367491920743/1000000000000000` |
| `k3` | `125931/20000, 28618611761/400000000, 3156595550244151/8000000000000, 325450336909319/1000000000000, 422109086971386743/1000000000000000` |
| `k4` | `3703/1000, 15051459/1000000, 2102139155819/20000000000, 5988531042193211/10000000000000, 1684059655286435729/4000000000000000` |

All are positive, so all four accepted vertices are Hurwitz on the declared residual shell.

### All-Frequency `SPR5`

Use the audited encoding
```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

Exact compactified Bernstein lower bounds below are minima over all 32 height corners for the named vertex and slab:

| vertex | slab lower bounds |
|---|---:|
| `k1` | `[0,1/2]: 703/125; [1/2,3/4]: 4037554171/20480000; [3/4,7/8]: 2147849763/32768000; [7/8,15/16]: 18586664237/1048576000; [15/16,1]: 3359/40000` |
| `k2` | `[0,1/4]: 25931/2500; [1/4,3/8]: 59591687/6553600; [3/8,7/16]: 2196022207/1048576000; [7/16,15/32]: 13862547127/33554432000; [15/32,31/64]: 64216289191/1073741824000; [31/64,63/128]: 40324200731/6871947673600; [63/128,1/2]: 8716096687/2684354560000; [1/2,1]: 1071/32000` |
| `k3` | `[0,1/16]: 302590049/209715200; [1/16,1/8]: 84747753/1310720000; [1/8,1/4]: 62993741/32768000; [1/4,1/2]: 708209/20480; [1/2,1]: 1` |
| `k4` | `[0,1/2]: 703/125; [1/2,3/4]: 1179469591/20480000; [3/4,7/8]: 374080213/32768000; [7/8,15/16]: 1465292789/1048576000; [15/16,31/32]: 96873713/6710886400; [31/32,125/128]: 9625246417/2684354560000; [125/128,63/64]: 1467959773007/34359738368000; [63/64,1]: 233853594677/1073741824000` |

Global strict compactified lower bound:
```text
8716096687/2684354560000 > 0.
```

Strict endpoint ledgers:
```text
t=0:
  k1: F_1(0)=a_15*8 >= 703/125 > 0
  k2: F_2(0)=a_25*8 >= 25931/2500 > 0
  k3: F_3(0)=a_35*8 >= 25931/2500 > 0
  k4: F_4(0)=a_45*8 >= 703/125 > 0

infinity:
  b0=1, so hat F_i(1)=1 for all four vertices.
```

The certificate passes with the adaptive selector. The prior fixed-selector failure at `h_j=47/1000`, `k2`, `t=31/33` was a failure of `(s+1)^5` on this local residual, not a no-selector result and not a target obstruction.

## Coverage Ledger

Previously certified local all-large `BND_(2,4)` coverage:
```text
23/1000 <= h_j <= 3/80        with (s+1)^5
3/80    <= h_j <= 9/200       with (s+1)^5
9/200   <= h_j <= 23/500      with (s+1)^5
23/500  <= h_j <= 931/20000   with (s+1)^5
```

New adaptive residual shell:
```text
931/20000 <= h_j <= 47/1000
```
with
```text
b(s)=s^5+255s^4+1000s^3+1000s^2+326s+8.
```

With overlap priority assigning the shared lower boundary to the prior fixed-selector certificate if needed, combined local all-large `BND_(2,4)` coverage is now:
```text
23/1000 <= h_j <= 47/1000
```
inside the `r=1/4` all-large chart.

This is still local and non-terminal. It is not a full top-level `BND_(2,4)` leaf certificate, not a 46-leaf cover, not a proof, not a counterexample, not an obstruction, not Verifier readiness, and not branch exhaustion.

## Conclusion Mapping

Computation result:
```text
BND_2_4_ADAPTIVE_P5_RESIDUAL_SHELL_47_1000_CERT_FOUND
```

Mathematical claim supported:
```text
For the declared local residual shell and the four accepted Kharitonov vertices,
the fixed adaptive exact-order-five numerator above gives strict Definition
11.1 all-frequency SPR5 positivity, with exact Hurwitz and selected-leaf
certificates.
```

Remaining proof obligations:
```text
Full BND_(2,4) top-level coverage, all other boundary-sector leaves, global
46-leaf coverage, final assembly, and any proof/counterexample decision for
the original fifth-order interval-family target remain open.
```

## Recommendation

PASS_AUDIT for the declared residual shell
```text
r=1/4, 931/20000 <= h_j <= 47/1000, j=1,...,5
```
only.

NEEDS_MORE_EVIDENCE remains for the full top-level `BND_(2,4)` leaf, the full boundary-sector manifest, the global cover, and the original target. No target obstruction is claimed.

COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_adaptive_p5_residual_shell_47_1000_1.md
