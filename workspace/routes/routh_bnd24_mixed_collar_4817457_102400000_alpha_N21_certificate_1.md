# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 311
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N21_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 311 for algebraic mixed-collar `BND_(2,4)` cell `N21`
- Computation artifacts: the route packets listed above and the exact `Q(alpha)` replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N21_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 311
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
cell N21 closed box:
  h1 in [0,H],
  h2 in [G,alpha],
  h3,h4,h5 in [0,alpha]
raw ownership:
  h1 < H, h2 > G, and h1,h2,h3,h4,h5 < alpha
```

Root isolation data:

```text
P(4817457/102400000)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0
```

Since

```text
P'(h)=1024h^3+13824h^2+131392h+251440 > 0
```

for `h>=0`, this isolates the unique positive boundary root. The exact replay
also used the certified strict width

```text
alpha-G > 722834637/500000000000000000 > 0.
```

Normalized replay coordinates:

```text
h1 = (23/1000) x1
h2 = G + (alpha-G) x2
h3 = alpha x3
h4 = alpha x4
h5 = alpha x5
0 <= x1,x2,x3,x4,x5 <= 1.
```

Endpoints and accepted Kharitonov vertices:

```text
l=(15/4-h1, 15/2-h2, 15/2-h3, 15/4-h4, 3/4-h5),
u=(25/4+h1, 25/2+h2, 25/2+h3, 25/4+h4, 5/4+h5),

k1=(l1,u2,u3,l4,l5), k2=(u1,l2,l3,u4,u5),
k3=(u1,u2,l3,l4,u5), k4=(l1,l2,u3,u4,l5).
```

Selected `BND_(2,4)` convention:

```text
Delta_0=1,
S_im = 2 Delta_m(k_i)-Delta_{m-1}(k_i),
S_11,...,S_15,S_21,S_22,S_23 > 0,  S_24 <= 0.
```

Primary selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed exact-order-five selector passed on the full closed ambient `N21`
box. The rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, and no exact subdivision was used.

Boundary cases:
- The face `h1=H` is certified as a closed-face bound but is assigned to
  lower-window/all-large priority, not to raw `N21` ownership.
- The face `h2=G` is certified as a closed-face bound but is assigned to the
  prior rational shell/all-large overlap.
- Any face `h_j=alpha` is certified only as auxiliary local closed-face
  evidence and is assigned to alpha-exterior bookkeeping. This packet makes no
  alpha-exterior coverage claim.
- The frequency endpoint `t=0` and compactified infinity are included in the
  endpoint/infinity ledger below.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N21` box. Therefore it certifies the
    selected contribution `N21 cap {S_24<=0}` as a subset of that box.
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
  - NONE inside the declared closed `N21` box, subject to the overlap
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
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds, rounded
    downward only after sign certification.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N21` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `3227/500` |
| `S_12` | `8 > 0` | `32352293/500000` |
| `S_13` | `72 > 0` | `723368979/1000000` |
| `S_14` | `243 > 0` | `225837489/125000` |
| `S_15` | `324 > 0` | `90287717/200000` |
| `S_21` | `2 > 0` | `23/2` |
| `S_22` | `8 > 0` | `71911931/1000000` |
| `S_23` | `72 > 0` | `33296323/500000` |
| `S_24` | `51 > 0`, `192 < 0`, `0 = 0` | `>= -43412829/1000000` |

The selected contribution is nonempty in the raw-owned part. At

```text
x=(0, 1/2, 0, 0, 999999/1000000),
h1=0,
h2=G+(alpha-G)/2,
h3=h4=0,
h5=(999999/1000000) alpha,
```

one has `h1<H`, `h2>G`, and all coordinates are below `alpha`. The exact
selected value is

```text
S_24(k2)
= 72352833600533151/2684354560000000
  - 2025547161534972628733151/3355443200000000000000 alpha
  + 163941650029178029/2048000000000000 alpha^2
  - 999999/320000 alpha^3
< -634550682649/500000000000 < 0.
```

Thus the raw `N21` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N21` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `3727/1000`, `34215793/1000000`, `94703977/250000`, `1093172323/1000000`, `31272109/40000` |
| `k2` | `25/4`, `7816193/200000`, `52946037/1000000`, `2457081/500000`, `1593473/250000` |
| `k3` | `25/4`, `35459517/500000`, `390235089/1000000`, `162941733/500000`, `105671419/250000` |
| `k4` | `3727/1000`, `3807529/250000`, `106115137/1000000`, `119982517/200000`, `423984071/1000000` |

Unlike the all-large high-corner algebraic residual, this `N21` sidecar has no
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
| `k1` | `118531/250000`, `242767/200000`, `38033/25000`, `221641/125000`, `965553/500000`, `98399/50000`, `197463/100000`, `556861/500000`, `482647/1000000` |
| `k2` | `752007/1000000`, `112067/250000`, `3993/20000`, `43799/1000000`, `4481/500000`, `757/250000`, `81/31250`, `1213/250000`, `877897/1000000` |
| `k3` | `76633/500000`, `38761/250000`, `13989/62500`, `50607/125000`, `331633/500000`, `809547/1000000`, `55287/62500`, `479997/500000`, `1` |
| `k4` | `351477/500000`, `436441/250000`, `783961/500000`, `1311639/1000000`, `233479/200000`, `218713/200000`, `31859/31250`, `55469/200000`, `277973/1000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 2:
hat F >= 2592297/1000000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N21`
box:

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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N21_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [0,23/1000],
h2 in [4817457/102400000,alpha],
h3,h4,h5 in [0,alpha],
closed-box pattern (Lo,Hi,Free,Free,Free),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Overlap priority and checksum:

```text
rank_311_cell: N21 only
local_packet_cell: N21
shell: (4817457/102400000, alpha)
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
cell_pattern: (Lo,Hi,Free,Free,Free)
raw_owned_part: h1<23/1000, h2>4817457/102400000, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/all-large
h2_equals_G_priority: prior rational shell/all-large overlap
alpha_faces_priority: alpha-exterior bookkeeping
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_BND24_empty_cells: 0
selected_BND24_subdivided_cells: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

- Remaining proof obligations:
  - Other algebraic mixed-collar cells in `(4817457/102400000,alpha)`.
  - The active Regulator classification after the rational mixed-collar
    closure.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N21` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N21` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N21_certificate_1.md
