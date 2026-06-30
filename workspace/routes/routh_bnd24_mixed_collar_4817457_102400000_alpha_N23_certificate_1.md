# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 312
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N23_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N21_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 312 for algebraic mixed-collar `BND_(2,4)` cell `N23`
- Computation artifacts: the route packets listed above and the exact `Q(alpha)` replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N23_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 312
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N23 closed box:
  h1 in [H,G],
  h2 in [G,alpha],
  h3 in [0,H],
  h4,h5 in [0,alpha]

closed-cell pattern:
  (Mid,Hi,Lo,Free,Free)

raw ownership:
  H < h1 < G,
  h2 > G,
  h3 < H,
  and h1,h2,h3,h4,h5 < alpha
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

Thus the displayed interval isolates the unique positive root `alpha`.

Normalized replay coordinates:

```text
h1 = H + (G-H)x1
h2 = G + (alpha-G)x2
h3 = H x3
h4 = alpha x4
h5 = alpha x5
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

The fixed exact-order-five selector passed on the full closed ambient `N23`
box. Therefore the exact rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was used.

Boundary cases:
- The faces `h1=H` and `h3=H` are certified as closed-face bounds but assigned
  to lower-window or adjacent-cell priority, not to new raw `N23` ownership.
- The faces `h1=G` and `h2=G` are certified as closed-face bounds but assigned
  to the prior rational shell/all-large overlap as appropriate.
- Any face `h_j=alpha` is certified only as auxiliary local closed-face
  evidence and is assigned to alpha-exterior bookkeeping. This packet makes no
  alpha-exterior coverage claim.
- The frequency endpoint `t=0` and compactified infinity are included in the
  endpoint/infinity ledger below.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N23` box. Therefore it certifies the
    selected contribution `N23 cap {S_24<=0}` as a subset of that box.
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
  - NONE inside the declared closed `N23` box, subject to the overlap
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
  - Tensor-Bernstein lower bounds below are exact rational lower bounds rounded
    downward after sign certification.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N23` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `6405909/1000000` |
| `S_12` | `8 > 0` | `64173323/1000000` |
| `S_13` | `72 > 0` | `358717153/500000` |
| `S_14` | `243 > 0` | `1792208607/1000000` |
| `S_15` | `324 > 0` | `447793837/1000000` |
| `S_21` | `2 > 0` | `5773/500` |
| `S_22` | `8 > 0` | `72231767/1000000` |
| `S_23` | `72 > 0` | `66901271/1000000` |

The selected inequality slot is mixed, so this is a nonempty selected
contribution, not a whole-selected ambient box:

```text
S_24 tensor-Bernstein signs:
  24 coefficients > 0,
  219 coefficients < 0,
  0 coefficients = 0.

positive coefficient certified lower bound: > 11181/20000
negative coefficient certified upper bound: < -579993/500000
```

Owned strict selected witness:

```text
x=(1/2,1/2,1/2,1/2,1/2),

h1=(H+G)/2 = 7172657/204800000,
h2=(G+alpha)/2,
h3=H/2 = 23/2000,
h4=h5=alpha/2.
```

This point has `H<h1<G`, `h2>G`, `h3<H`, and all coordinates below `alpha`.
At this point,

```text
S_24(k2)
= 33305706861043336477298287/
   3435973836800000000000000
 - 4702323001975413511140462993/
   8589934592000000000000000 alpha
 + 152589728487180253/
   83886080000000000 alpha^2
 - 1287172657/819200000 alpha^3

< -4014163217071/250000000000 < 0.
```

Thus the raw `N23` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N23` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `1851477/500000`, `16969069/500000`, `187848861/500000`, `1084362809/1000000`, `775490739/1000000` |
| `k2` | `6273/1000`, `39252383/1000000`, `13294483/250000`, `5077987/1000000`, `329319/50000` |
| `k3` | `6273/1000`, `1112619/15625`, `98217021/250000`, `165741649/500000`, `429948913/1000000` |
| `k4` | `1851477/500000`, `15074951/1000000`, `104983121/1000000`, `296833451/500000`, `419559409/1000000` |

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
| `k1` | `475327/1000000`, `1214913/1000000`, `761577/500000`, `355131/200000`, `967023/500000`, `1970959/1000000`, `395501/200000`, `277867/250000`, `118971/250000` |
| `k2` | `377131/500000`, `450569/1000000`, `201411/1000000`, `44677/1000000`, `9377/1000000`, `1613/500000`, `677/250000`, `1213/250000`, `220283/250000` |
| `k3` | `7761/50000`, `78649/500000`, `56531/250000`, `406617/1000000`, `41509/62500`, `404981/500000`, `88479/100000`, `479997/500000`, `1` |
| `k4` | `351477/500000`, `873799/500000`, `98153/62500`, `65729/50000`, `585187/500000`, `109651/100000`, `1022363/1000000`, `137859/500000`, `274843/1000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 2:
hat F >= 67711/25000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N23`
box:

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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N23_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,4817457/102400000],
h2 in [4817457/102400000,alpha],
h3 in [0,23/1000],
h4,h5 in [0,alpha],
closed-box pattern (Mid,Hi,Lo,Free,Free),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all four accepted Kharitonov vertices are Hurwitz and the same fixed
exact-order-five numerator `(s+1)^5` gives strict all-frequency `SPR5`
positivity on all four vertices. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Overlap priority and checksum:

```text
rank_312_cell: N23 only
local_packet_cell: N23
shell: (4817457/102400000, alpha)
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
cell_pattern: (Mid,Hi,Lo,Free,Free)
raw_owned_part: 23/1000<h1<4817457/102400000,
                h2>4817457/102400000,
                h3<23/1000,
                all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h3_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap as appropriate
h2_equals_G_priority: prior rational shell/all-large overlap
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
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

- Remaining proof obligations:
  - Other algebraic mixed-collar cells in `(4817457/102400000,alpha)`.
  - The active second algebraic batch cells `N24`, `N25`, `N31`, and `N32`.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N23` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N23` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N23_certificate_1.md
