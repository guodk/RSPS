# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 324
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N52_certificate_1.md`
- Nearby algebraic sidecar format/context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N42_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`

Filled computation-audit paths:
- Problem file:
  `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: user-specified local algebraic mixed-below-alpha selected
  `BND_(2,4)` sidecar cell `N52`, matching `STATUS.md` row 324
- Computation artifacts: the route packets listed above and the exact inline
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N52_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, log file, verifier artifact, or unrelated route artifact was edited.
This assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 324
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h)=256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000,12043643/256000000)
```

Root isolation:

```text
P(4817457/102400000)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0

P'(h)=1024h^3+13824h^2+131392h+251440 > 0
for h>=0.
```

Thus the displayed interval isolates the unique positive root `alpha`, and
`G<alpha`.

Certified local cell:

```text
cell N52 closed box:
  h1 in [H,G],
  h2 in [0,H],
  h3,h4 in [0,G],
  h5 in [G,alpha]

closed-cell pattern:
  (Mid,Lo,NotHi,NotHi,Hi)

raw owned interior:
  H < h1 < G,
  h2 < H,
  h3,h4 < G,
  h5 > G,
  all h_j < alpha.
```

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1
   = 23/1000 + (2462257/102400000)x1,
h2 = H x2,
h3 = G x3,
h4 = G x4,
h5 = G + (alpha-G)x5,
0 <= x1,x2,x3,x4,x5 <= 1.
```

Accepted endpoints and Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5),
k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5),
k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` convention:

```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0.
```

First selector tested and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed exact-order-five selector passed on the full closed ambient `N52`
box. Therefore the exact rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was used.

- Constraints:
  - Selected-leaf priority inequalities are certified on the full closed
    ambient `N52` box by exact tensor-Bernstein signs over `Q(alpha)`.
  - Hurwitz determinant inequalities are certified on the full closed ambient
    box for all four accepted Kharitonov vertices.
  - All-frequency `SPR5` positivity is certified for the fixed numerator
    `(s+1)^5` using the audited compactified `F_SPR5(t)` encoding.
- Boundary cases:
  - The `H`-threshold faces `h1=H` and `h2=H` are certified here only as
    auxiliary faces and assigned to lower-window or adjacent-cell priority.
  - The `G` faces `h1=G`, `h3=G`, `h4=G`, and `h5=G` are certified here only
    as auxiliary faces and assigned to the prior rational shell or all-large
    overlap as appropriate.
  - The alpha face `h5=alpha` is certified here only as an auxiliary closed
    face and assigned to alpha-exterior bookkeeping.
  - The zero faces of `h2,h3,h4`, the endpoint frequency `t=0`, and
    compactified infinity are included in the closed certificate.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N52` box. Therefore it certifies
    the selected contribution `N52 cap {S_24<=0}` as a subset of that box.
  - The first eight priority tests defining the selected `BND_(2,4)` leaf are
    strictly positive on the full closed box.
  - The selected contribution is nonempty by the strict raw-owned witness in
    the selected-leaf ledger.
  - The fixed selector is checked for all four accepted Kharitonov vertices.
  - For fixed `b`, the compactified numerator
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in each height variable,
    so the all-frequency check reduces to the 32 height corners and exact
    univariate Bernstein coefficients on the declared `u`-slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N52` box, subject to the overlap
    convention above.
  - Other algebraic mixed-below-alpha cells, alpha-exterior bookkeeping,
    non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover, the
    46-leaf atlas, final assembly, and the original fifth-order
    interval-family target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic was run inline with `uv run python -B -u -` using
    `fractions.Fraction`.
  - Algebraic coefficients were represented in `Q(alpha)` as cubic
    representatives modulo
    `256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0`.
  - Signs were certified by exact rational interval evaluation on the
    isolating interval for `alpha`, refining the interval only when needed.
    Zero was accepted only for the exact zero representative.
  - Tensor-Bernstein lower and upper bounds were computed on the unit height
    box, and compactified univariate Bernstein coefficients were computed on
    the frequency slabs listed below.
- Representative checks:
  - The selected-leaf ledger has strict positive signs for the first eight
    priority tests and mixed signs for `S_24`; hence this is a nonempty
    selected contribution, not a whole-selected ambient box.
  - The four-vertex Hurwitz ledger has strict positive determinant lower
    bounds for `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has strict positive compactified
    Bernstein lower bounds on every vertex, height corner, and slab.
- Reproducibility notes:
  - Bernstein coefficient lower bounds are exact rational lower bounds
    obtained from the algebraic sign certificates.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - No numerical root finder, floating SDP, sampled-frequency check,
    WSPR-only evidence, pairwise segment evidence, theorem proof, or black-box
    proof substitute is used.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein sign counts on the full closed `N52`
box. The displayed rational numbers are certified lower bounds for positive
tests; for the mixed selected slot, the displayed values are a positive lower
bound for one positive coefficient and a negative upper bound for one negative
coefficient.

| test | coefficients | certified sign bound |
|---|---:|---:|
| `S_11` | `2 positive, 0 zero, 0 negative` | `>= 1281/200 > 0` |
| `S_12` | `8 positive, 0 zero, 0 negative` | `>= 7972/125 > 0` |
| `S_13` | `72 positive, 0 zero, 0 negative` | `>= 713253/1000 > 0` |
| `S_14` | `243 positive, 0 zero, 0 negative` | `>= 182139/100 > 0` |
| `S_15` | `324 positive, 0 zero, 0 negative` | `>= 222799/500 > 0` |
| `S_21` | `2 positive, 0 zero, 0 negative` | `>= 5773/500 > 0` |
| `S_22` | `8 positive, 0 zero, 0 negative` | `>= 72533/1000 > 0` |
| `S_23` | `72 positive, 0 zero, 0 negative` | `>= 17009/250 > 0` |
| `S_24` | `9 positive, 0 zero, 234 negative` | positive coefficient `>= 173/250 > 0`; negative coefficient `<= -537/250 < 0` |

The selected slot is mixed, so the whole closed ambient box is not wholly in
the selected leaf. The raw-owned center

```text
x=(1/2,1/2,1/2,1/2,1/2),

h1=(H+G)/2 = 7172657/204800000,
h2=H/2 = 23/2000,
h3=h4=G/2 = 4817457/204800000,
h5=(G+alpha)/2
```

lies in the strict raw-owned interior: `H<h1<G`, `h2<H`, `h3,h4<G`,
`h5>G`, and all coordinates are below `alpha`. At this point,

```text
S_24(k2)
= -8135176458333090366878572489502401/
    879609302220800000000000000000000
   -23413935003988528539/
    104857600000000000 alpha
   -1/2 alpha^2

< -9877/500 < 0.
```

Thus the raw `N52` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified rational lower bounds for
the exact tensor-Bernstein coefficients of
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N52` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1851/500, 33739/1000, 9338/25, 1097777/1000, 96461/125` |
| `k2` | `6273/1000, 39403/1000, 53833/1000, 2203/500, 1143/200` |
| `k3` | `6273/1000, 8864/125, 38943/100, 162949/500, 84541/200` |
| `k4` | `1851/500, 15139/1000, 13262/125, 150771/250, 21197/50` |

All entries are strictly positive. The rank-114 all-large high-corner Hurwitz
boundary zero does not occur as an owned raw point in this mixed cell because
`h1,h3,h4<=G<alpha` and `h2<=H<alpha`; the auxiliary face `h5=alpha` alone
does not create the all-large high-corner boundary.

### All-Frequency `SPR5` Ledger

For fixed `b=(s+1)^5`, the audited quintic formula is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5.
```

Every compactified Bernstein coefficient for all four vertices, all 32 height
corners, and all 9 slabs was strictly positive:

```text
4 vertices * 32 height corners * 9 slabs * 6 degree-five coefficients
= 6912 positive algebraic Bernstein coefficients.
```

There were no zero or negative compactified Bernstein coefficients. The table
lists certified lower bounds by vertex and slab in the slab order displayed
above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `237/500, 247/200, 1541/1000, 447/250, 97/50, 987/500, 1977/1000, 1103/1000, 19/40` |
| `k2` | `187/250, 89/200, 197/1000, 21/500, 1/125, 1/500, 1/500, 1/250, 177/200` |
| `k3` | `77/500, 31/200, 111/500, 401/1000, 82/125, 801/1000, 219/250, 951/1000, 1` |
| `k4` | `351/500, 441/250, 317/200, 663/500, 59/50, 553/500, 1031/1000, 277/1000, 11/40` |

Global strict compactified lower bound:

```text
997592150387/429496729600000 > 0.
```

This global bound occurs for `k2`, height corner `(1,1,1,1,1)`, slab
`[31/64,1/2]`, Bernstein coefficient index `1`. The corresponding algebraic
coefficient is

```text
19231423320457/2147483648000000
  - 591327/4194304 alpha,
```

with the certified positive rational lower bound displayed above. Therefore
`F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout the
closed ambient cell.

### Endpoint Ledger

At `t=0`, `F_i(0)=a_{i5}b5=a_{i5}` for the fixed selector.

```text
k1,k4: a5 = 3/4-h5 >= 3/4-alpha
       > 3/4 - 12043643/256000000
       = 179956357/256000000 > 0.

k2,k3: a5 = 5/4+h5 >= 5/4+G
       = 132817457/102400000 > 0.
```

### Infinity Ledger

At compactified infinity:

```text
b0=1, so hat F_i(1)=1
```

for all four vertices. Thus the numerator is exact order five and has strict
positive endpoint and infinity ledgers.

### Overlap Priority Ledger

- The `H`-threshold faces `h1=H` and `h2=H` are certificate evidence only for
  this packet and are assigned to lower-window or adjacent-cell priority.
- The `G` faces `h1=G`, `h3=G`, `h4=G`, and `h5=G` are certificate evidence
  only here and are assigned to the prior rational shell or all-large overlap
  as appropriate.
- The alpha face `h5=alpha` is certificate evidence only here and is assigned
  to alpha-exterior bookkeeping.
- The raw owned part is `23/1000<h1<4817457/102400000`,
  `h2<23/1000`, `h3,h4<4817457/102400000`,
  `h5>4817457/102400000`, and all `h_j<alpha` inside the displayed closed
  box.

### Checksum Ledger

```text
rank_324_cell: N52 only
local_packet_cell: N52
newly_certified_cells: N52
algebraic_mixed_collar_shell: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
closed_cell_pattern: (Mid,Lo,NotHi,NotHi,Hi)
raw_owned_pattern: H<h1<G, h2<H, h3<G, h4<G, h5>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
h4_equals_G_priority: prior rational shell/all-large overlap
h5_equals_G_priority: prior rational shell/all-large overlap
h5_equals_alpha_priority: alpha-exterior bookkeeping
selected_BND24_whole_closed_cell: no
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_priority_tests_certified_strict_positive: 8
selected_slot_S24_mixed_sign: 1
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
positive_frequency_bernstein_coefficients: 6912
zero_or_negative_frequency_bernstein_coefficients: 0
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N52_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
H=23/1000,
G=4817457/102400000,
alpha as above,
h1 in [H,G],
h2 in [0,H],
h3,h4 in [0,G],
h5 in [G,alpha],
closed-box pattern (Mid,Lo,NotHi,NotHi,Hi),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all earlier selected-leaf priority tests are strictly positive, all four
accepted Kharitonov vertices are Hurwitz, and the fixed exact-order-five
numerator `(s+1)^5` gives strict all-frequency `SPR5` positivity on all four
vertices, including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Remaining proof obligations:
  - The other active final algebraic batch cells `N45`, `N51`, `N53`, and
    `N54`.
  - Alpha-exterior bookkeeping and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this artifact certifies only the `N52`
mixed-below-alpha collar cell at `r=1/4`. It is not a theorem proof, not a
counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not a branch exhaustion claim.

## Recommendation

PASS_AUDIT for this local/non-terminal single-cell certificate only.

NEEDS_MORE_EVIDENCE remains for the other final algebraic batch cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N52_certificate_1.md
