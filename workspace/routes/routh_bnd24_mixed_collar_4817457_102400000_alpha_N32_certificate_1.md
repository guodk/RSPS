# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 316
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N32_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 316 for algebraic
  mixed-collar selected `BND_(2,4)` sidecar cell `N32`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 316
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N32 closed box:
  h1 in [H,G],
  h2 in [0,H],
  h3 in [G,alpha],
  h4,h5 in [0,alpha]

closed-cell pattern:
  (Mid,Lo,Hi,Free,Free)

raw ownership:
  H < h1 < G, h2 < H, h3 > G, and all h_j < alpha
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
h1 = H + (G-H)x1,
h2 = H x2,
h3 = G + (alpha-G)x3,
h4 = alpha x4,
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

The fixed selector passed on the full closed ambient `N32` box. The exact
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
    raw `N32` ownership.
  - The closed faces `h1=G` and `h3=G` are certified as auxiliary closed-face
    evidence and assigned to the prior rational shell/all-large overlap as
    appropriate.
  - Any face with some `h_j=alpha` is certified only as auxiliary local face
    evidence and assigned to alpha-exterior bookkeeping.
  - The frequency endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledgers.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N32` box. Therefore it certifies
    the selected contribution `N32 cap {S_24<=0}` as a subset of that box.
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
  - NONE inside the declared closed `N32` box, subject to the overlap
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
    isolating interval for `alpha`. Zero was accepted only for the exact zero
    cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u))`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds from
    the algebraic sign intervals.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N32` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `327982543/51200000` |
| `S_12` | `8 > 0` | `8163432647/128000000` |
| `S_13` | `72 > 0` | `75004521632256543903/104857600000000000` |
| `S_14` | `243 > 0` | `615453443957845807887925208202225799/343597383680000000000000000000000` |
| `S_15` | `324 > 0` | `2517893469209032608925539845869112141219057/5629499534213120000000000000000000000000` |
| `S_21` | `2 > 0` | `5773/500` |
| `S_22` | `8 > 0` | `18592648437/256000000` |
| `S_23` | `72 > 0` | `90521545150418018660904293/1342177280000000000000000` |
| `S_24` | `15 > 0`, `228 < 0`, `0 = 0` | `>= -15468830493688733051395206273140601/343597383680000000000000000000000` |

The full closed ambient box is not wholly selected: the `S_24` tensor
Bernstein coefficients have both signs. The selected contribution is nonempty
in the raw-owned part. At

```text
x=(1/2,0,1/2,0,1/2),

h1=(H+G)/2=7172657/204800000,
h2=0,
h3=(G+alpha)/2,
h4=0,
h5=alpha/2,
```

one has `H<h1<G`, `h2<H`, `h3>G`, and all coordinates are below `alpha`. The
exact selected value is

```text
S_24(k2)
= 4246759227755549907/335544320000000000
  - 686449940707/1638400000 alpha
  - 57/8 alpha^2
< -2372418315625375863/335544320000000000 < 0.
```

Thus the raw `N32` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N32` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `379182543/102400000, 34549643303/1024000000, 78542405106688543903/209715200000000000, 744418826003670147301983564298225799/687194767360000000000000000000000, 8720991274139673117021229801375909086627057/11258999068426240000000000000000000000000` |
| `k2` | `6273/1000, 20198536437/512000000, 143712103936792879460904293/2684354560000000000000000, 3028108686474585553827743230859399/687194767360000000000000000000000, 1005464243689800320400862960008261321710557/175921860444160000000000000000000000000000` |
| `k3` | `6273/1000, 7266257457/102400000, 25502353420618488551/65536000000000000, 223955930523976482546843554000779399/687194767360000000000000000000000, 74363142952790331136040525448578817123310557/175921860444160000000000000000000000000000` |
| `k4` | `379182543/102400000, 1550330416811/102400000000, 285132974285328727508981093/2684354560000000000000000, 1008128757724071328801/1677721600000000000, 1424923878439303366720630512008111/3355443200000000000000000000000` |

Unlike the all-large high-corner algebraic residual, this `N32` sidecar has no
Hurwitz zero coefficient on its closed ambient box. All four accepted vertices
are Hurwitz throughout the closed cell.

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
| `k1` | `2427519927/5120000000, 40063999991/32768000000, 2056095236037/1342177280000, 2991773331/1677721600, 13007696685061/6710886400000, 84745909608549/42949672960000, 1619972657/819200000, 36166865291/32768000000, 19473780017/40960000000` |
| `k2` | `24532595849/32768000000, 14943957207651/33554432000000, 8285304337/41943040000, 1426233529739/33554432000000, 8869883725687/1073741824000000, 91549585513583/34359738368000000, 24939798401399/10737418240000000, 19874857/4096000000, 29055999997/32768000000` |
| `k3` | `25258958223/163840000000, 203219291/1310720000, 7462901167501/33554432000000, 3365352599/8388608000, 22035511308521/33554432000000, 860834270890237/1073741824000000, 30105985764795269/34359738368000000, 3895738143/4096000000, 1` |
| `k4` | `179956357/256000000, 2355337477643/1342177280000, 66252874617/41943040000, 44429205646523/33554432000000, 50667334121967/42949672960000, 37989499734085679/34359738368000000, 4223999999/4096000000, 9108619433/32768000000, 45202663469/163840000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 1:
hat F >= 24939798401399/10737418240000000 > 0.
```

The exact algebraic coefficient behind this global minimum is

```text
45044687544589/2147483648000000
  - 8314911/20971520 alpha,
```

whose positivity is certified by the displayed rational lower bound. Therefore
`F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout the
closed ambient cell. There is no fixed-selector failing vertex, frequency
slab, Bernstein coefficient, rank-114 selector use, or subdivision to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N32` box:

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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N32_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,4817457/102400000],
h2 in [0,23/1000],
h3 in [4817457/102400000,alpha],
h4,h5 in [0,alpha],
closed-box pattern (Mid,Lo,Hi,Free,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Overlap priority and checksum:

```text
rank_316_cell: N32 only
local_packet_cell: N32
shell: (4817457/102400000, alpha)
G: 4817457/102400000
H: 23/1000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
closed_cell_pattern: (Mid,Lo,Hi,Free,Free)
raw_owned_part: H<h1<G, h2<H, h3>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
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
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N32` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N32` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N32_certificate_1.md
