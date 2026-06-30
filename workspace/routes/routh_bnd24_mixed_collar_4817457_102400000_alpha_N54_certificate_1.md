# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 326
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N54_certificate_1.md`
- Nearby algebraic sidecar style/context packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 326 for algebraic
  mixed-collar selected `BND_(2,4)` sidecar cell `N54`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N54_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route artifact remains modified
in the final workspace state. This assigned route artifact is the only final
file produced by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 326
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N54 closed box:
  h1,h2,h3 in [H,G],
  h4 in [0,H],
  h5 in [G,alpha]

closed-cell pattern:
  (Mid,Mid,Mid,Lo,Hi)

raw ownership:
  H < h1,h2,h3 < G,
  h4 < H,
  h5 > G,
  and all h_j < alpha.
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

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1
h2 = H + (G-H)x2
h3 = H + (G-H)x3
h4 = H x4
h5 = G + (alpha-G)x5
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

The fixed exact-order-five selector passed on the full closed ambient `N54`
box. Therefore the exact rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was used.

- Constraints:
  - The selected-leaf priority inequalities and four-vertex Hurwitz
    inequalities were checked on the full closed height box by exact
    tensor-Bernstein bounds over `Q(alpha)`.
  - All-frequency positivity was checked for the fixed selector on all four
    accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the source-theorem bridge from the
    four supplied vertices to the interval family for this local cell.
- Boundary cases:
  - The faces `h1=H`, `h2=H`, `h3=H`, and `h4=H` are certified as auxiliary
    closed-face evidence and assigned to lower-window/adjacent-cell priority.
  - The faces `h1=G`, `h2=G`, `h3=G`, and `h5=G` are certified as auxiliary
    closed-face evidence and assigned to the prior rational shell/all-large
    overlap as appropriate.
  - Any face with some `h_j=alpha`, here in particular the face `h5=alpha`,
    is certified only as auxiliary local face evidence and assigned to
    alpha-exterior bookkeeping.
  - The frequency endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledgers.

## Exhaustiveness
- Argument:
  - This packet certifies the full closed ambient `N54` box. The selected-leaf
    ledger has strictly positive lower bounds for all earlier priority tests
    and all tensor-Bernstein coefficients of `S_24` are strictly negative.
    Hence the entire closed ambient box lies in the selected `BND_(2,4)` leaf
    under the accepted deterministic first-high/first-low overlap convention.
  - Hurwitz positivity is checked for all four accepted Kharitonov vertices
    on the full closed box.
  - For fixed `b`, the compactified numerator
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in each height variable,
    so the all-frequency check reduces to the 32 height corners and exact
    univariate Bernstein coefficients on the declared `u`-slabs.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N54` box, subject to the overlap
    convention above.
  - Other algebraic mixed-collar cells, alpha-exterior pieces, off-chart
    `BND_(2,4)` residuals, other leaves, the 46-leaf atlas, final assembly,
    and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` via
    `uv run python -B -`.
  - Algebraic coefficients were represented as cubic elements of `Q(alpha)`
    modulo
    `256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0`.
  - Signs were certified by exact rational interval evaluation on refined
    isolating intervals for `alpha`. Zero was accepted only for the exact zero
    cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u))`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds
    rounded downward only after exact sign certification.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N54` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `327982543/51200000` |
| `S_12` | `8 > 0` | `3274094257489/51200000000` |
| `S_13` | `72 > 0` | `75109752817691082989/104857600000000000` |
| `S_14` | `243 > 0` | `4837172663975874506740929/2621440000000000000000` |
| `S_15` | `324 > 0` | `3024503197881570575474210092175209/6710886400000000000000000000000` |
| `S_21` | `2 > 0` | `5773/500` |
| `S_22` | `8 > 0` | `3700621692239/51200000000` |
| `S_23` | `72 > 0` | `36420073131945767977378193/536870912000000000000000` |

The selected inequality is strictly negative on the whole closed box:

```text
S_24 tensor-Bernstein signs:
  0 coefficients > 0,
  243 coefficients < 0,
  0 coefficients = 0.

largest certified upper bound among S_24 coefficients:
  -36174249041558465041/3276800000000000000 < 0
  at coefficient index (0,0,0,0,0).
```

Consequently the whole closed ambient `N54` box is selected `BND_(2,4)`. A
strict raw-owned witness is the midpoint

```text
x=(1/2,1/2,1/2,1/2,1/2),
h1=h2=h3=(H+G)/2,
h4=H/2,
h5=(G+alpha)/2.
```

This point has `H<h1,h2,h3<G`, `h4<H`, `h5>G`, and all coordinates below
`alpha`. At this point,

```text
S_24(k2)
= -15242898574573502226480900281016001/
    879609302220800000000000000000000
   -1902625751139807805144277393/
    8589934592000000000000000 alpha
   -1/2 alpha^2

< -111/4 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N54` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `1851/500`, `1353/40`, `15003/40`, `1110313/1000`, `780499/1000` |
| `k2` | `6273/1000`, `1571/40`, `26829/500`, `4517/1000`, `5859/1000` |
| `k3` | `6273/1000`, `71079/1000`, `78101/200`, `165759/500`, `214997/500` |
| `k4` | `1851/500`, `301/20`, `26343/250`, `298671/500`, `52488/125` |

No Hurwitz determinant has a zero or negative Bernstein coefficient on this
closed ambient sidecar box. The all-large alpha-boundary zero from rank 114
does not occur here because `h1,h2,h3<=G<alpha` and `h4<=H<alpha`. All four
accepted vertices are Hurwitz throughout the full closed cell.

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

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

For all four vertices, all 32 height corners, and all 6 degree-five Bernstein
coefficients on each of the 9 slabs, every coefficient was strictly positive:

```text
4 vertices * 9 slabs * 32 height corners * 6 coefficients
= 6912 positive algebraic Bernstein coefficients.
```

The table lists certified lower bounds for each vertex/slab row, in the slab
order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `12/25`, `1241/1000`, `773/500`, `1793/1000`, `389/200`, `1979/1000`, `1983/1000`, `553/500`, `19/40` |
| `k2` | `749/1000`, `89/200`, `197/1000`, `43/1000`, `1/125`, `1/500`, `1/500`, `1/250`, `221/250` |
| `k3` | `157/1000`, `157/1000`, `223/1000`, `401/1000`, `329/500`, `201/250`, `439/500`, `953/1000`, `1` |
| `k4` | `351/500`, `1769/1000`, `1589/1000`, `133/100`, `148/125`, `1109/1000`, `517/500`, `11/40`, `273/1000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 1:

hat F coefficient =
  19538245165227/2147483648000000
  - 591327/4194304 alpha

>= 1058956519341/429496729600000
> 1/500 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N54`
box:

```text
k1,k4: a5 = 3/4-h5 >= 3/4-alpha
       > 3/4 - 12043643/256000000
       = 179956357/256000000 > 0.

k2,k3: a5 = 5/4+h5 >= 5/4+G
       = 132817457/102400000 > 0.
```

At compactified infinity:

```text
b0=1, so hat F_i(1)=1
```

for all four vertices. Thus the numerator is exact order five and has strict
positive endpoint and infinity ledgers.

### Overlap Priority Ledger

- The faces `h1=H`, `h2=H`, `h3=H`, and `h4=H` are certificate evidence only
  for this packet and are assigned to lower-window/adjacent-cell priority.
- The faces `h1=G`, `h2=G`, `h3=G`, and `h5=G` are certificate evidence only
  here and are assigned to the prior rational shell/all-large overlap as
  appropriate.
- Any face with some `h_j=alpha`, in this cell only `h5=alpha`, is certificate
  evidence only here and is assigned to alpha-exterior bookkeeping.
- The raw owned part is
  `23/1000<h1,h2,h3<4817457/102400000`,
  `h4<23/1000`,
  `h5>4817457/102400000`,
  and all `h_j<alpha` inside the displayed closed box.

### Checksum Ledger

```text
rank_326_cell: N54 only
local_packet_cell: N54
algebraic_mixed_collar: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
closed_cell_pattern: (Mid,Mid,Mid,Lo,Hi)
raw_owned_pattern: H<h1<G, H<h2<G, H<h3<G, h4<H, h5>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h3_equals_H_priority: lower-window/adjacent-cell
h4_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h2_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
h5_equals_G_priority: prior rational shell/all-large overlap
alpha_faces_priority: alpha-exterior bookkeeping
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
selected_priority_tests_certified_strict_positive: 8
selected_BND24_whole_closed_cell: yes
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
frequency_bernstein_coefficients_positive: 6912
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

Prior-route checksum context:

| artifact | sha256 |
|---|---|
| rank-114 algebraic residual selector packet | `c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726` |
| preceding rational `N54` certificate | `1f345c3e220327dceb06f78f755b8f750f08594fc5269c666532b80e1d619c63` |
| `SPR5` encoding packet | `1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4` |
| fixed-`b` Kharitonov bridge packet | `308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145` |
| algebraic `N12` style/context packet | `29ed08c65934751246aa3962c16eee05057808cc8ec51c2a16b3cc078847c1e1` |
| algebraic `N43` style/context packet | `0381eaae939c320881fd457790f635127a884569ea21c68a384582671b8d801b` |

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N54_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2,h3 in [23/1000,4817457/102400000],
h4 in [0,23/1000],
h5 in [4817457/102400000,alpha],
closed-box pattern (Mid,Mid,Mid,Lo,Hi),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the whole closed cell lies in the selected `BND_(2,4)` leaf. On the full
closed ambient cell, all four accepted Kharitonov vertices are Hurwitz and the
same fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency
`SPR5` positivity on all four vertices, including `t=0` and compactified
infinity. The fixed-`b` Kharitonov bridge packet supplies the local
interval-family step for this supplied numerator.

- Remaining proof obligations:
  - Other algebraic mixed-collar cells in `(4817457/102400000,alpha)`, including
    the other active final-batch cells if not separately certified.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N54` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N54` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N54_certificate_1.md
