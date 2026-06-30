# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 317
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N34_certificate_1.md`
- Existing same-batch calibration packets:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N23_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N25_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md`.

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 317 for algebraic
  mixed-collar selected `BND_(2,4)` cell `N34`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N34_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 317
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N34 closed box:
  h1,h2 in [H,G],
  h3 in [G,alpha],
  h4 in [0,H],
  h5 in [0,alpha]

closed-cell pattern:
  (Mid,Mid,Hi,Lo,Free)

raw ownership:
  H < h1,h2 < G, h3 > G, h4 < H, and all h_j < alpha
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

Thus the displayed interval isolates the unique positive root `alpha`, and
`G<alpha`.

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1
h2 = H + (G-H)x2
h3 = G + (alpha-G)x3
h4 = H x4
h5 = alpha x5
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

The fixed selector passed on the full closed ambient `N34` box. The exact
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
  - The closed faces `h1=H`, `h2=H`, and `h4=H` are certified as auxiliary
    closed-face evidence and assigned to lower-window/adjacent-cell priority,
    not to new raw `N34` ownership.
  - The closed faces `h1=G`, `h2=G`, and `h3=G` are certified as auxiliary
    closed-face evidence and assigned to prior rational shell/all-large
    overlap as appropriate.
  - Any face with some `h_j=alpha` is certified only as auxiliary local face
    evidence and assigned to alpha-exterior bookkeeping.
  - The frequency endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledgers.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N34` box. Therefore it certifies
    the selected contribution `N34 cap {S_24<=0}` as a subset of that box.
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
  - NONE inside the declared closed `N34` box, subject to the overlap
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
  - Signs were certified by exact rational interval evaluation on refined
    isolating intervals for `alpha`. Zero was accepted only for the exact zero
    cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds from
    the algebraic sign intervals.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

Input artifact checksums recorded during this audit:

```text
1a0a8ea4db7e343f579aba8e4c19989893cef7a9e6edc8dde07809844f60ada4  routes/computation_spr5_encoding_1.md
308bd0108528714ab56792bb7fccf61261a88c28a3cdcc5148f594945572f145  routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md
c293e25d1f8e85bb42c8f745c49516f765f55fe066a8462ec2febb2d1ddb3726  routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md
61e485f3282507c0b9948b3f97d65b54be47b64aa7b7d692382f4f887416c895  routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N34_certificate_1.md
d0f11881959cf74244137e2bf91d8fdc5284332da703c1ab493f25f421424d0c  routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md
```

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N34` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `327982543/51200000` |
| `S_12` | `8 > 0` | `3274094257289/51200000000` |
| `S_13` | `72 > 0` | `3760984704314819617623/5242880000000000000` |
| `S_14` | `243 > 0` | `949692245700330573905357/524288000000000000000` |
| `S_15` | `324 > 0` | `757570009031737887556034073202361/1677721600000000000000000000000` |
| `S_21` | `2 > 0` | `5773/500` |
| `S_22` | `8 > 0` | `3703083949239/51200000000` |
| `S_23` | `72 > 0` | `90254949284117765690378907/1342177280000000000000000` |

The selected inequality slot is mixed, so this is a nonempty selected
contribution, not a whole-selected ambient box:

```text
S_24 tensor-Bernstein signs:
  3 coefficients > 0,
  240 coefficients < 0,
  0 coefficients = 0.

positive coefficient certified lower bound:
  > 73872619017078209/131072000000000000

negative coefficient certified upper bound:
  < -166406936539577509807/52428800000000000000
```

Owned strict selected witness:

```text
x=(1/2,1/2,1/2,0,0),

h1=h2=(H+G)/2=7172657/204800000,
h3=(G+alpha)/2,
h4=0,
h5=0.
```

This point has `H<h1,h2<G`, `h3>G`, `h4<H`, and all coordinates below
`alpha`. At this point,

```text
S_24(k2)
= 11263091990949411133261337/
   8589934592000000000000000
 - 32401444021359488073/
   167772160000000000 alpha
 - 23/8 alpha^2

< -133675697783134030596767687/
   17179869184000000000000000 < 0.
```

Thus the raw `N34` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N34` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `379182543/102400000, 3463685528789/102400000000, 3938325403399056417623/10485760000000000000, 1146865196964834867500857/1048576000000000000000, 2623924133052943213816126617202361/3355443200000000000000000000000` |
| `k2` | `6273/1000, 4024261549239/102400000000, 143242281664448409018378907/2684354560000000000000000, 1241737989437351372070734760802901/274877906944000000000000000000000, 412311205664273669853415223663728853008343/70368744177664000000000000000000000000000` |
| `k3` | `6273/1000, 36405158133/512000000, 25572824597637778919/65536000000000000, 91127124678719215207992504806242901/274877906944000000000000000000000, 30258182454437132791762834012559901990928343/70368744177664000000000000000000000000000` |
| `k4` | `379182543/102400000, 157820189810666849/10485760000000000, 113207648350632391403938193/1073741824000000000000000, 638532710420189252398600951/1073741824000000000000000, 29573163103227401084601442009440552910626857/70368744177664000000000000000000000000000` |

Unlike the all-large high-corner algebraic residual, this `N34` sidecar has no
Hurwitz zero coefficient on its closed ambient box. All four accepted vertices
are Hurwitz throughout the full closed cell.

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

All `4*32*9*6 = 6912` compactified Bernstein coefficients are strictly
positive. The table lists certified lower bounds for each vertex/slab row, in
the slab order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1229149071/2560000000, 4013786771/3276800000, 257113472621/167772160000, 2992621203/1677721600, 13019121760261/6710886400000, 84845004648549/42949672960000, 1622327857/819200000, 36272849291/32768000000, 31148199/65536000` |
| `k2` | `24567923849/32768000000, 14960149207651/33554432000000, 4150038941/20971520000, 721648488493/16777216000000, 4607607754181/536870912000000, 48784869039637/17179869184000000, 6618477542577/2684354560000000, 9937429/2048000000, 2898213229/3276800000` |
| `k3` | `2577174997/16384000000, 25746056827/163840000000, 935401848847/4194304000000, 3369591959/8388608000, 22092636684521/33554432000000, 863311646890237/1073741824000000, 30195240861627269/34359738368000000, 3907514143/4096000000, 1` |
| `k4` | `179956357/256000000, 2355985157643/1342177280000, 33133824081/20971520000, 4444626909377/3355443200000, 25340573696637/21474836480000, 3799551988665137/3435973836800000, 33/32, 4517375863/16384000000, 22441285033/81920000000` |

Global strict compactified lower bound:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 1
exact algebraic coefficient:
  8272699273599/536870912000000
  - 1442463/5242880 alpha
certified lower bound:
  6618477542577/2684354560000000 > 0
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N34` box:

```text
k1,k4: a5 = 3/4-h5 >= 3/4-alpha
       > 3/4 - 12043643/256000000
       = 179956357/256000000 > 0.

k2,k3: a5 = 5/4+h5 >= 5/4 > 0.
```

At compactified infinity:

```text
b0=1, so hat F_i(1)=1
```

for all four vertices. Thus the numerator is exact order five and has strict
positive endpoint and infinity ledgers.

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N34_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1,h2 in [23/1000,4817457/102400000],
h3 in [4817457/102400000,alpha],
h4 in [0,23/1000],
h5 in [0,alpha],
closed-box pattern (Mid,Mid,Hi,Lo,Free),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Overlap priority and checksum:

```text
rank_317_cell: N34 only
local_packet_cell: N34
shell: (4817457/102400000, alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
cell_pattern: (Mid,Mid,Hi,Lo,Free)
raw_owned_part: H<h1,h2<G, h3>G, h4<H, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h4_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h2_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
alpha_faces_priority: alpha-exterior bookkeeping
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
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

- Remaining proof obligations:
  - Other active algebraic mixed-collar sidecar cells in
    `(4817457/102400000,alpha)`.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N34` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N34` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N34_certificate_1.md
