# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`; no workspace-local
  `memory.md` was present
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 325
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N53_certificate_1.md`
- Nearby algebraic sidecar packets for format and overlap conventions:
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N25_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md`,
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`,
  and
  `routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`

Filled computation-audit paths:
- Problem file:
  `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 325 for algebraic
  mixed-collar selected `BND_(2,4)` sidecar cell `N53`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N53_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, log file, verifier artifact, or unrelated route file was edited. This
assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 325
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
cell N53 closed box:
  h1,h2 in [H,G],
  h3 in [0,H],
  h4 in [0,G],
  h5 in [G,alpha]

closed-cell pattern:
  (Mid,Mid,Lo,NotHi,Hi)

raw owned interior:
  H < h1,h2 < G,
  h3 < H,
  h4 < G,
  h5 > G,
  all h_j < alpha.
```

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1
   = 23/1000 + (2462257/102400000)x1,
h2 = H + (G-H)x2
   = 23/1000 + (2462257/102400000)x2,
h3 = H x3,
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

The fixed selector passed on the full closed ambient `N53` box. Therefore the
rank-114 algebraic selector over `Q(alpha)` was not used, no adaptive selector
was used, and no exact subdivision was used.

- Constraints:
  - The selected-leaf priority inequalities are certified on the full closed
    ambient `N53` box by exact tensor-Bernstein signs over `Q(alpha)`.
  - Hurwitz determinant inequalities are certified on the full closed ambient
    box for all four accepted Kharitonov vertices.
  - All-frequency `SPR5` positivity is certified for the fixed numerator
    `(s+1)^5` using the audited compactified `F_SPR5(t)` encoding.
- Boundary cases:
  - The faces `h1=H`, `h2=H`, and `h3=H` are certified here as auxiliary
    closed faces and assigned to lower-window or adjacent-cell priority.
  - The faces `h1=G`, `h2=G`, `h4=G`, and `h5=G` are certified here as
    auxiliary closed faces and assigned to prior rational shell or all-large
    overlap priority.
  - The face `h5=alpha`, and any alpha face inherited by closure bookkeeping,
    is certified here only as auxiliary local face evidence and assigned to
    alpha-exterior bookkeeping. This packet makes no alpha-exterior coverage
    claim.
  - The faces `h3=0` and `h4=0`, the endpoint frequency `t=0`, and
    compactified infinity are included in the closed certificate.

## Exhaustiveness
- Argument:
  - This packet certifies exactly the single local cell `N53` with the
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
    32 height corners and the exact univariate Bernstein coefficients on each
    declared compactified-frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N53` box and overlap convention.
  - Other active algebraic mixed-below-alpha cells, alpha-exterior
    bookkeeping, non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover,
    the 46-leaf atlas, final assembly, and the original fifth-order
    interval-family target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic was run inline with `uv run python -B -u -` using
    Python standard-library `fractions.Fraction`.
  - Algebraic coefficients were represented in `Q(alpha)` as cubic
    representatives modulo
    `256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0`.
  - Signs were certified by exact rational interval evaluation on the
    isolating interval for `alpha`, refined only when needed. Zero was
    accepted only for the exact zero representative.
  - Tensor-Bernstein lower and upper bounds were computed on the unit height
    box. Compactified univariate Bernstein coefficients were computed on the
    frequency slabs listed below.
- Representative checks:
  - The selected-leaf ledger places the whole closed `N53` box in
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

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein sign counts on the full closed `N53`
box. The displayed rational numbers are certified lower bounds for positive
tests and a certified upper bound for the negative selected slot.

| test | tensor degree | coefficient count | certified sign bound |
|---|---:|---:|---:|
| `S_11` | `(1,0,0,0,0)` | 2 | `>= 1281/200 > 0` |
| `S_12` | `(1,1,1,0,0)` | 8 | `>= 12799/200 > 0` |
| `S_13` | `(2,1,2,1,1)` | 72 | `>= 715297/1000 > 0` |
| `S_14` | `(2,2,2,2,2)` | 243 | `>= 912809/500 > 0` |
| `S_15` | `(2,2,2,2,3)` | 324 | `>= 55834/125 > 0` |
| `S_21` | `(1,0,0,0,0)` | 2 | `>= 5773/500 > 0` |
| `S_22` | `(1,1,1,0,0)` | 8 | `>= 72231/1000 > 0` |
| `S_23` | `(2,1,2,1,1)` | 72 | `>= 67493/1000 > 0` |
| `S_24` | `(2,2,2,2,2)` | 243 | `<= -537/250 < 0` |

The exact largest tensor-Bernstein coefficient of the selected slot is already
negative:

```text
S_24 max coefficient =
-7041551046797057041/3276800000000000000 < 0,
at tensor index (0,0,0,0,0).
```

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
ambient `N53` cell. The raw-owned center

```text
h1=h2=(H+G)/2=7172657/204800000,
h3=H/2=23/2000,
h4=G/2=4817457/204800000,
h5=(G+alpha)/2
```

lies in the strict raw-owned interior, and the whole-box selected-slot ledger
gives `S_24(k2)<0` there.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified rational lower bounds for
the exact tensor-Bernstein coefficients of
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N53` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `1851/500, 33849/1000, 46823/125, 137553/125, 193387/250` |
| `k2` | `6273/1000, 9813/250, 26737/500, 5077/1000, 3293/500` |
| `k3` | `6273/1000, 8882/125, 78407/200, 331483/1000, 107487/250` |
| `k4` | `1851/500, 7537/500, 104983/1000, 596851/1000, 419559/1000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed ambient cell. The rank-114 all-large high-corner
Hurwitz boundary zero does not occur as an owned raw point in this mixed cell
because `h1,h2<=G<alpha`, `h3<=H<alpha`, and `h4<=G<alpha`.

### All-Frequency `SPR5` Ledger

For fixed `b=(s+1)^5`, the audited quintic formula is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2)t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0)t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1)t^2
    + (-a3 b5 + a4 b4 - a5 b3)t
    + a5 b5,
```

with

```text
b0=1, b1=5, b2=10, b3=10, b4=5, b5=1.
```

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

All `4*32*9*6 = 6912` compactified Bernstein coefficients are strictly
positive. The table lists certified lower bounds for each vertex/slab row, in
the slab order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `19/40, 617/500, 1541/1000, 1789/1000, 971/500, 247/125, 99/50, 277/250, 19/40` |
| `k2` | `753/1000, 9/20, 201/1000, 11/250, 9/1000, 3/1000, 1/500, 1/250, 881/1000` |
| `k3` | `31/200, 157/1000, 113/500, 203/500, 331/500, 807/1000, 441/500, 239/250, 1` |
| `k4` | `351/500, 353/200, 198/125, 331/250, 589/500, 1103/1000, 257/250, 11/40, 137/500` |

Global strict compactified lower bound:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 2
exact algebraic coefficient:
  2455906607369/268435456000000 - 71775/524288 alpha
certified lower bound:
  727041654719/268435456000000 > 1/500 > 0
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing
vertex, frequency slab, Bernstein coefficient, rank-114 selector use, or
subdivision to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N53` box:

| vertices | lower endpoint bound | endpoint consequence |
|---|---:|---|
| `k1,k4` | `3/4-alpha > 3/4-12043643/256000000 = 179956357/256000000` | `F_i(0)>0` |
| `k2,k3` | `5/4+G = 132817457/102400000` | `F_i(0)>0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

### Overlap Priority Ledger

- The `H`-threshold faces `h1=H`, `h2=H`, and `h3=H` are certified but are
  assigned to lower-window or adjacent-cell priority. The raw owned part has
  `H<h1,h2` and `h3<H`.
- The `G` faces `h1=G`, `h2=G`, `h4=G`, and `h5=G` are certified but assigned
  to the prior rational shell or all-large overlap at
  `G=4817457/102400000`. The raw owned part has `h1,h2<G`, `h4<G`, and
  `h5>G`.
- The alpha face `h5=alpha`, and any alpha face inherited by closure
  bookkeeping, is certified as auxiliary local closed-face evidence and
  assigned to alpha-exterior bookkeeping. The raw owned part has all
  `h_j<alpha`.
- The faces `h3=0` and `h4=0` are included in the closed certificate and
  create no conflict with the stated overlap priorities.
- Certification is on the full closed ambient box for convenience; new local
  ownership is only the raw interior displayed in the finite-universe ledger.

### Checksum Ledger

```text
rank_325_cell: N53 only
local_packet_cell: N53
newly_certified_cells: N53
algebraic_mixed_collar_shell: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
closed_cell_pattern: (Mid,Mid,Lo,NotHi,Hi)
raw_owned_part: H<h1,h2<G, h3<H, h4<G, h5>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h3_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h2_equals_G_priority: prior rational shell/all-large overlap
h4_equals_G_priority: prior rational shell/all-large overlap
h5_equals_G_priority: prior rational shell/all-large overlap
alpha_faces_priority: alpha-exterior bookkeeping
selected_BND24_whole_closed_cell: yes
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
rank_114_algebraic_selector:
  s^5+255s^4+1000s^3+1000s^2+beta s+963/125
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
selected_priority_tests_certified_strict_positive: 8
selected_slot_S24_strictly_negative: 1
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
positive_frequency_bernstein_coefficients: 6912
zero_or_negative_frequency_bernstein_coefficients: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N53_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
H=23/1000,
G=4817457/102400000,
alpha as above,
h1,h2 in [H,G],
h3 in [0,H],
h4 in [0,G],
h5 in [G,alpha],
closed-box pattern (Mid,Mid,Lo,NotHi,Hi),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed ambient
cell. On that closed cell, all four accepted Kharitonov vertices are Hurwitz
and the same fixed exact-order-five numerator `(s+1)^5` gives strict
all-frequency `SPR5` positivity on all four vertices, including `t=0` and
infinity. The fixed-`b` Kharitonov bridge packet supplies the local
interval-family step for this supplied numerator.

- Remaining proof obligations:
  - The other active algebraic mixed-below-alpha cells in the final batch:
    `N45`, `N51`, `N52`, and `N54`.
  - Alpha-exterior bookkeeping and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this artifact certifies only the `N53`
mixed-below-alpha collar cell at `r=1/4`. It is not a theorem proof, not a
counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not a branch exhaustion claim.

## Recommendation

PASS_AUDIT for this local/non-terminal single-cell certificate only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N53_FIXED_SELECTOR_CERT_FOUND
PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N53_certificate_1.md
