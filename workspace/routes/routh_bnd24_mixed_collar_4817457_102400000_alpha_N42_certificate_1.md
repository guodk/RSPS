# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 320
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N42_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N23_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 320 for algebraic
  mixed-collar selected `BND_(2,4)` cell `N42`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N42_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 320
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N42 closed box:
  h1 in [H,G],
  h2 in [0,H],
  h3 in [0,G],
  h4 in [G,alpha],
  h5 in [0,alpha]

closed-cell pattern:
  (Mid,Lo,NotHi,Hi,Free)

raw ownership:
  H < h1 < G, h2 < H, h3 < G, h4 > G, and all h_j < alpha
```

Root isolation data:

```text
P(4817457/102400000)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0

P'(z)=1024z^3+13824z^2+131392z+251440 > 0 for z>=0.
```

Thus `alpha` is the unique root in the displayed interval and `G<alpha`.

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1 = 23/1000 + (2462257/102400000)x1,
h2 = H x2,
h3 = G x3,
h4 = G + (alpha-G)x4,
h5 = alpha x5,
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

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

Primary exact-order-five selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector passed on the full closed ambient `N42` box. The exact
rank-114 algebraic selector

```text
s^5+255s^4+1000s^3+1000s^2+beta s+963/125,
beta in Q(alpha),
```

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
  - The closed faces `h1=H` and `h2=H` are certified as auxiliary closed-face
    evidence and assigned to lower-window/adjacent-cell priority, not to new
    raw `N42` ownership.
  - The closed faces `h1=G`, `h3=G`, and `h4=G` are certified as auxiliary
    closed-face evidence and assigned to the prior rational shell/all-large
    overlap as appropriate.
  - Any face with some `h_j=alpha` is certified only as auxiliary local face
    evidence and assigned to alpha-exterior bookkeeping.
  - The frequency endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledgers.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N42` box. Therefore it certifies
    the selected contribution `N42 cap {S_24<=0}` as a subset of that box.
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
  - NONE inside the declared closed `N42` box, subject to the overlap
    convention above.
  - Other algebraic mixed-collar cells, alpha-exterior pieces, off-chart
    `BND_(2,4)` residuals, other leaves, the 46-leaf atlas, final assembly,
    and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` via
    `uv run python -B -u -`.
  - Algebraic coefficients were represented as cubic elements of `Q(alpha)`
    modulo
    `256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0`.
  - Signs were certified by exact rational interval evaluation on the
    isolating interval for `alpha`, refined as needed. Zero was accepted only
    for the exact zero cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u))`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds from
    algebraic sign intervals, rounded downward when displayed.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N42` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `1281/200` |
| `S_12` | `8 > 0` | `7972/125` |
| `S_13` | `72 > 0` | `714543/1000` |
| `S_14` | `243 > 0` | `891961/500` |
| `S_15` | `324 > 0` | `222799/500` |
| `S_21` | `2 > 0` | `5773/500` |
| `S_22` | `8 > 0` | `72533/1000` |
| `S_23` | `72 > 0` | `67443/1000` |
| `S_24` | `24 > 0`, `219 < 0`, `0 = 0` | positive coefficient `>=239/500`; negative coefficient `< -553/500` |

The full closed ambient box is not wholly selected: the `S_24` tensor
Bernstein coefficients have both signs. The selected contribution is nonempty
in the raw-owned part. At

```text
x=(1/2,1/2,1/2,1/2,1/2),

h1=(H+G)/2=7172657/204800000,
h2=H/2=23/2000,
h3=G/2=4817457/204800000,
h4=(G+alpha)/2,
h5=alpha/2,
```

one has `H<h1<G`, `h2<H`, `h3<G`, `h4>G`, and all coordinates below `alpha`.
The exact selected value is

```text
S_24(k2)
= 1104067738885850810314311570657599/
   879609302220800000000000000000000
 - 1663973208090115701086370193/
   4294967296000000000000000 alpha
 - 1171530568621239649/
   83886080000000000 alpha^2

< -8501/500 < 0.
```

Thus the raw `N42` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N42` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `1851/500, 33739/1000, 74833/200, 107913/100, 96461/125` |
| `k2` | `6273/1000, 39403/1000, 6692/125, 2203/500, 1143/200` |
| `k3` | `6273/1000, 8864/125, 195493/500, 162949/500, 84541/200` |
| `k4` | `1851/500, 15139/1000, 13262/125, 600949/1000, 424701/1000` |

No Hurwitz determinant has a zero or negative Bernstein coefficient on this
closed ambient sidecar box. All four accepted vertices are Hurwitz throughout
the full closed cell.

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
| `k1` | `237/500, 152/125, 1523/1000, 222/125, 387/200, 1971/1000, 1977/1000, 221/200, 19/40` |
| `k2` | `151/200, 447/1000, 197/1000, 21/500, 1/125, 1/500, 1/500, 1/250, 221/250` |
| `k3` | `77/500, 31/200, 111/500, 201/500, 661/1000, 807/1000, 881/1000, 239/250, 1` |
| `k4` | `351/500, 437/250, 157/100, 329/250, 293/250, 1099/1000, 41/40, 277/1000, 11/40` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 1:

hat F coefficient =
1574606780771/107374182400000
  - 2750847/10485760 alpha

>= 1/500 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N42` box:

| vertices | lower endpoint bound | endpoint consequence |
|---|---:|---|
| `k1,k4` | `3/4-alpha > 3/4-12043643/256000000 = 179956357/256000000` | `F_i(0)>0` |
| `k2,k3` | `5/4` | `F_i(0)>0` |

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has strict positive endpoint and
infinity ledgers.

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N42_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,4817457/102400000],
h2 in [0,23/1000],
h3 in [0,4817457/102400000],
h4 in [4817457/102400000,alpha],
h5 in [0,alpha],
closed-box pattern (Mid,Lo,NotHi,Hi,Free),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Overlap priority and checksum:

```text
rank_320_cell: N42 only
local_packet_cell: N42
shell: (4817457/102400000, alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
closed_cell_pattern: (Mid,Lo,NotHi,Hi,Free)
raw_owned_part: H<h1<G, h2<H, h3<G, h4>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
h4_equals_G_priority: prior rational shell/all-large overlap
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
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

- Remaining proof obligations:
  - Other algebraic mixed-collar cells in `(4817457/102400000,alpha)`.
  - The active third algebraic batch cells `N34`, `N35`, `N41`, and `N43`.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N42` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N42` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N42_certificate_1.md
