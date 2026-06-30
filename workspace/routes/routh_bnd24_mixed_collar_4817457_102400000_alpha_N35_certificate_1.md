# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local
  `memory.md` was present
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including the active rank-318
  algebraic mixed-collar dispatch
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N35_certificate_1.md`
- Existing same-algebraic-batch packets were consulted for format and overlap
  convention: `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`
  and the completed algebraic cells listed in `STATUS.md`.

Filled computation-audit paths:
- Problem file:
  `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: user-specified local algebraic mixed-below-alpha selected
  `BND_(2,4)` sidecar cell `N35`
- Computation artifacts: the route packets listed above and the exact inline
  replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, log file, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 318
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h)=256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000,12043643/256000000)
```

Root isolation:

```text
P(4817457/102400000) < 0,
P(12043643/256000000) > 0,
P'(h)=1024h^3+13824h^2+131392h+251440 > 0 for h>=0.
```

Certified local cell:

```text
cell N35 closed box:
  h1,h2 in [H,G],
  h3 in [G,alpha],
  h4 in [H,alpha],
  h5 in [0,H]

closed-cell pattern:
  (Mid,Mid,Hi,NotLo,Lo)

raw owned interior:
  H < h1,h2 < G,
  h3 > G,
  h4 > H,
  h5 < H,
  all h_j < alpha.
```

Normalized replay coordinates:

```text
h1 = H + (G-H)x1
   = 23/1000 + (2462257/102400000)x1,
h2 = H + (G-H)x2
   = 23/1000 + (2462257/102400000)x2,
h3 = G + (alpha-G)x3,
h4 = H + (alpha-H)x4,
h5 = H x5,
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

The fixed selector passed on the full closed ambient `N35` box. Therefore the
rank-114 algebraic selector over `Q(alpha)` was not used, no adaptive selector
was used, and no exact subdivision was used.

- Constraints:
  - Selected-leaf priority inequalities are certified on the full closed
    ambient `N35` box by exact tensor-Bernstein signs over `Q(alpha)`.
  - Hurwitz determinant inequalities are certified on the full closed ambient
    box for all four accepted Kharitonov vertices.
  - All-frequency `SPR5` positivity is certified for the fixed numerator
    `(s+1)^5` using the audited compactified `F_SPR5(t)` encoding.
- Boundary cases:
  - The faces `h1=H`, `h2=H`, `h4=H`, and `h5=H` are certified here as
    auxiliary faces and assigned to lower-window or adjacent-cell priority.
  - The faces `h1=G`, `h2=G`, and `h3=G` are certified here as auxiliary
    faces and assigned to the prior rational shell/all-large overlap.
  - The faces `h3=alpha` and `h4=alpha` are certified here as auxiliary
    faces and assigned to alpha-exterior bookkeeping; they are not new raw
    ownership for this packet.
  - The face `h5=0`, the endpoint frequency `t=0`, and compactified infinity
    are included in the closed certificate.

## Exhaustiveness
- Argument:
  - This packet certifies exactly the single local cell `N35` with the
    displayed closed ambient box and overlap convention.
  - The selected-leaf ledger has strict positive signs for the first eight
    priority tests and strict negative sign for all Bernstein coefficients of
    `S_24`; hence the whole closed ambient box lies in the selected
    `BND_(2,4)` leaf.
  - Hurwitz positivity and all-frequency positivity are checked for all four
    accepted Kharitonov vertices on the full closed ambient box.
  - For fixed `b`, the compactified frequency numerator
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus all-frequency positivity is exhausted by checking the
    32 height corners and the exact univariate Bernstein coefficients on
    each declared compactified-frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N35` box and overlap convention.
  - Other algebraic mixed-below-alpha cells, alpha-exterior bookkeeping,
    non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover, the
    46-leaf atlas, final assembly, and the original fifth-order
    interval-family target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic was run inline with `uv run python -B -` using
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
  - The selected-leaf ledger places the whole closed `N35` box in
    `BND_(2,4)`.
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

The table gives exact tensor-Bernstein sign counts on the full closed `N35`
box. The displayed rational numbers are certified lower bounds for positive
tests and a certified upper bound for the negative selected slot.

| test | coefficients | certified sign bound |
|---|---:|---:|
| `S_11` | `2 positive, 0 zero, 0 negative` | `>= 327982543/51200000 > 0` |
| `S_12` | `8 positive, 0 zero, 0 negative` | `>= 3274094257289/51200000000 > 0` |
| `S_13` | `72 positive, 0 zero, 0 negative` | `>= 376522527548057547191/524288000000000000 > 0` |
| `S_14` | `243 positive, 0 zero, 0 negative` | `>= 616855847181333899637583732582641799/343597383680000000000000000000000 > 0` |
| `S_15` | `324 positive, 0 zero, 0 negative` | `>= 170811452742326006087226075730051688373/343597383680000000000000000000000000 > 0` |
| `S_21` | `2 positive, 0 zero, 0 negative` | `>= 5773/500 > 0` |
| `S_22` | `8 positive, 0 zero, 0 negative` | `>= 3703083949239/51200000000 > 0` |
| `S_23` | `72 positive, 0 zero, 0 negative` | `>= 34256053606887323841/524288000000000000 > 0` |
| `S_24` | `0 positive, 0 zero, 243 negative` | `<= -182272860576914253857/26214400000000000000 < 0` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
ambient `N35` cell. The raw-owned center

```text
h1=h2=(H+G)/2=7172657/204800000,
h3=(G+alpha)/2,
h4=(H+alpha)/2,
h5=23/2000
```

lies in the strict raw-owned interior and satisfies `S_24(k2)<0` by the
whole-box selected-slot ledger.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified rational lower bounds for
the exact tensor-Bernstein coefficients of
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N35` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `379182543/102400000`, `3463685528789/102400000000`, `394256597456481227191/1048576000000000000`, `746188399518940009413637352678641799/687194767360000000000000000000000`, `547048132791502230948957520069372587873/687194767360000000000000000000000000` |
| `k2` | `6273/1000`, `4024261549239/102400000000`, `54954230317953981391/1048576000000000000`, `5615476158899541864549999563/1073741824000000000000000000`, `7148501150279116793572149443699/1073741824000000000000000000000` |
| `k3` | `6273/1000`, `36405158133/512000000`, `25632138751814290919/65536000000000000`, `371423790285190136654830468661/1073741824000000000000000000`, `472822485033047043961599186605453/1073741824000000000000000000000` |
| `k4` | `379182543/102400000`, `157820189810666849/10485760000000000`, `564746158640244495916053151/5368709120000000000000000`, `639092942080113968359916681439/1073741824000000000000000000`, `2329134813066948227313161954101/5368709120000000000000000000` |

All entries are strictly positive. The rank-114 all-large high-corner Hurwitz
boundary zero does not occur as an owned raw point in this mixed cell because
`h1,h2<=G<alpha` and `h5<=H<alpha`.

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

There were no zero or negative compactified Bernstein coefficients. Least
certified lower bounds by vertex:

| vertex | least certified lower bound | location |
|---|---:|---|
| `k1` | `4865367183/10240000000` | bits `(1,1,1,1,0)`, slab `[3/4,1]`, Bernstein index `3` |
| `k2` | `1897984362661/671088640000000` | bits `(1,1,1,1,1)`, slab `[31/64,1/2]`, Bernstein index `2` |
| `k3` | `13343533709/81920000000` | bits `(1,1,1,1,1)`, slab `[0,1/4]`, Bernstein index `4` |
| `k4` | `22428973747/81920000000` | bits `(1,1,1,1,1)`, slab `[3/4,1]`, Bernstein index `1` |

Global strict compactified lower bound:

```text
1897984362661/671088640000000 > 0.
```

This global bound occurs for `k2`, height corner `(1,1,1,1,1)`, slab
`[31/64,1/2]`, Bernstein coefficient index `2`. The corresponding algebraic
coefficient is

```text
1985443238123/134217728000000 - (333339/1310720) alpha,
```

with certified positive rational lower bound displayed above. Therefore
`F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout the
closed ambient cell.

### Endpoint Ledger

At `t=0`, `F_i(0)=a_{i5}b5=a_{i5}` for the fixed selector.

```text
k1,k4: a5 = 3/4-h5 >= 3/4-H = 727/1000 > 0.
k2,k3: a5 = 5/4+h5 >= 5/4 > 0.
```

### Infinity Ledger

At compactified infinity:

```text
b0=1, so hat F_i(1)=1
```

for all four vertices. Thus the numerator is exact order five and has strict
positive endpoint and infinity ledgers.

### Overlap Priority Ledger

- The `H`-threshold faces `h1=H`, `h2=H`, `h4=H`, and `h5=H` are certified
  but are assigned to lower-window or adjacent-cell priority. The raw owned
  part has `H<h1,h2`, `h4>H`, and `h5<H`.
- The `G` faces `h1=G`, `h2=G`, and `h3=G` are certified but assigned to the
  prior rational shell/all-large overlap at `G=4817457/102400000`. The raw
  owned part has `h1,h2<G` and `h3>G`.
- The alpha faces `h3=alpha` and `h4=alpha` are certified as auxiliary
  closed faces and assigned to alpha-exterior bookkeeping. The raw owned part
  has all `h_j<alpha`.
- The face `h5=0` is included in the closed certificate and creates no
  conflict with the stated overlap priorities.
- Certification is on the full closed ambient box for convenience; new local
  ownership is only the raw interior displayed in the finite-universe ledger.

### Checksum Ledger

```text
rank_318_cell: N35 only
local_packet_cell: N35
newly_certified_cells: N35
algebraic_mixed_collar_shell: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
closed_cell_pattern: (Mid,Mid,Hi,NotLo,Lo)
selected_BND24_whole_closed_cell: yes
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_priority_tests_certified_strict_positive: 8
selected_slot_S24_strictly_negative: 1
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N35_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
H=23/1000,
G=4817457/102400000,
alpha as above,
h1,h2 in [H,G],
h3 in [G,alpha],
h4 in [H,alpha],
h5 in [0,H],
closed-box pattern (Mid,Mid,Hi,NotLo,Lo),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the closed ambient cell.
On the full closed cell, all four accepted Kharitonov vertices are Hurwitz and
the fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency
`SPR5` positivity on all four vertices, including `t=0` and infinity. The
fixed-`b` Kharitonov bridge packet supplies the local interval-family step
for this supplied numerator.

- Remaining proof obligations:
  - The other active algebraic mixed-below-alpha cells in the rank-317 to
    rank-321 batch.
  - Alpha-exterior bookkeeping and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this artifact certifies only the `N35`
mixed-below-alpha collar cell at `r=1/4`. It is not a theorem proof, not a
counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not a branch exhaustion claim.

## Recommendation

PASS_AUDIT for this local/non-terminal single-cell certificate only.

BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N35_FIXED_SELECTOR_CERT_FOUND
PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md
