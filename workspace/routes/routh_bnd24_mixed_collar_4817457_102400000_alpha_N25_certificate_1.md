# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 314
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N25_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 314 for algebraic
  mixed-collar selected `BND_(2,4)` cell `N25`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N25_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. No
optional computation log was written; this assigned output file is the only
persistent output artifact left by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 314
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
cell N25 closed box:
  h1 in [H,G],
  h2 in [G,alpha],
  h3,h4 in [H,alpha],
  h5 in [0,H]
closed-cell pattern: (Mid,Hi,NotLo,NotLo,Lo)
raw ownership:
  H < h1 < G, h2 > G, h3 > H, h4 > H, h5 < H,
  and all coordinates are below alpha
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

for `h>=0`, this isolates the unique positive boundary root in the displayed
interval.

Normalized replay coordinates:

```text
h1 = H + (G-H)x1
h2 = G + (alpha-G)x2
h3 = H + (alpha-H)x3
h4 = H + (alpha-H)x4
h5 = H x5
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

Primary selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed exact-order-five selector passed on the full closed auxiliary `N25`
box. The rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, and no exact subdivision was used.

Boundary cases:
- The face `h1=H` is certified as a closed-face bound but assigned to
  lower-window/all-large or adjacent-cell priority.
- The faces `h1=G` and `h2=G` are certified as closed-face bounds but assigned
  to the prior rational shell/all-large overlap as appropriate.
- The threshold faces `h3=H`, `h4=H`, and `h5=H` are certified as closed-face
  bounds but assigned to lower-window, adjacent-cell, or all-large priority as
  appropriate.
- Faces with `h2=alpha`, `h3=alpha`, or `h4=alpha` are certified only as
  auxiliary local closed-face evidence and are assigned to alpha-exterior
  bookkeeping. This packet makes no alpha-exterior coverage claim.
- The frequency endpoint `t=0` and compactified infinity are included in the
  endpoint/infinity ledger below.

## Exhaustiveness
- Argument:
  - This packet certifies the single algebraic sidecar cell `N25` on the full
    closed box displayed above, with the overlap priorities recorded below.
  - The selected-leaf ledger has strict positive certified lower bounds for
    all earlier priority tests and a strict negative certified upper bound for
    `S_24`. Hence the whole closed auxiliary box is in the selected
    `BND_(2,4)` leaf under the deterministic priority convention.
  - The Hurwitz ledger has strict positive exact tensor-Bernstein lower bounds
    for `Delta_1,...,Delta_5` at all four accepted vertices.
  - The all-frequency ledger has strict positive exact compactified
    Bernstein lower bounds on the listed frequency slabs for all four accepted
    vertices.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the declared closed `N25` box under the overlap convention.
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
  - Signs were certified by exact rational interval evaluation on the
    isolating interval for `alpha`, refined only until the sign separated.
    Zero was accepted only for the exact zero cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds after
    sign certification in `Q(alpha)`.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
auxiliary `N25` box, and `S_24` is strictly negative on the whole closed box.
The table records the tensor-Bernstein degree, coefficient count, and a
certified sign bound for the extremal coefficient.

| test | tensor degree | coefficient count | certified sign bound |
|---|---:|---:|---:|
| `S_11` | `(1,0,0,0,0)` | 2 | `>= 327982543/51200000 > 0` |
| `S_12` | `(1,1,1,0,0)` | 8 | `>= 336200896817173151/5242880000000000 > 0` |
| `S_13` | `(2,1,2,1,1)` | 72 | `>= 15083813697334478113/20971520000000000 > 0` |
| `S_14` | `(2,2,2,2,2)` | 243 | `>= 617032211793033068893713577030641799/343597383680000000000000000000000 > 0` |
| `S_15` | `(2,2,2,2,3)` | 324 | `>= 170906514375540176239209990812417768373/343597383680000000000000000000000000 > 0` |
| `S_21` | `(1,0,0,0,0)` | 2 | `>= 5773/500 > 0` |
| `S_22` | `(1,1,1,0,0)` | 8 | `>= 9251554227461/128000000000 > 0` |
| `S_23` | `(2,1,2,1,1)` | 72 | `>= 175390994002938179730453151/2684354560000000000000000 > 0` |
| `S_24` | `(2,2,2,2,2)` | 243 | `<= -573378449869948824313/104857600000000000000 < 0` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
auxiliary cell. The raw-owned part is nonempty; for example
`x1=x2=x3=x4=x5=1/2` gives

```text
H < h1 < G,  h2 > G,  h3 > H,  h4 > H,  h5 < H,
and all coordinates are below alpha.
```

Since `S_24<0` on the entire closed cell, this raw-owned point is a strict
selected `BND_(2,4)` witness.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified rational lower bounds for
the exact algebraic tensor-Bernstein coefficients of
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N25` box.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `379182543/102400000`, `355615043018773151/10485760000000000`, `3159109610729316883/8388608000000000`, `746571891931509086297799197126641799/687194767360000000000000000000000`, `547352581282016335356412613747258667873/687194767360000000000000000000000000` |
| `k2` | `6273/1000`, `10054498227461/256000000000`, `281365658730584812588053151/5368709120000000000000000`, `14375617970536577246065977816408821/2748779069440000000000000000000000`, `18300161676493062834241989760288429133/2748779069440000000000000000000000000` |
| `k3` | `6273/1000`, `7294015107761/102400000000`, `10282325295038553807077/26214400000000000000`, `950844903044254653862910508504408821/2748779069440000000000000000000000`, `1210425561575336174367485077326112429133/2748779069440000000000000000000000000` |
| `k4` | `379182543/102400000`, `394550474337075851/26214400000000000`, `282209911354443938107944293/2684354560000000000000000`, `3192696011246380822799417823/5368709120000000000000000`, `2908922570595620771154956337659097/6710886400000000000000000000000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed auxiliary cell. Unlike the all-large high-corner
algebraic residual, this `N25` sidecar has no Hurwitz zero coefficient on its
closed auxiliary box.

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
| `k1` | `1229149071/2560000000`, `4989533071/4096000000`, `64054918327/41943040000`, `74688349113/41943040000`, `13019229656707/6710886400000`, `3396373706787/1717986918400`, `1624683057/819200000`, `18215645071/16384000000`, `19461468731/40960000000` |
| `k2` | `12521623213/16384000000`, `766201986809/1677721600000`, `42854630861/209715200000`, `1537035103739/33554432000000`, `2114871329963/214748364800000`, `118136053856303/34359738368000000`, `759193683271/268435456000000`, `19874857/4096000000`, `3613533071/4096000000` |
| `k3` | `26687067399/163840000000`, `5375953139/32768000000`, `1551462652181/6710886400000`, `8606615129/20971520000`, `11198164631221/16777216000000`, `87300378598849/107374182400000`, `15251732653570693/17179869184000000`, `1971956357/2048000000`, `1` |
| `k4` | `727/1000`, `94097057819/53687091200`, `20639389071/13107200000`, `1382401691401/1048576000000`, `787690085877/671088640000`, `295184026321429/268435456000000`, `1049844357/1024000000`, `1802025829/6553600000`, `44857947461/163840000000` |

Global strict compactified lower bound:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 2
exact algebraic coefficient:
  (1091864342633 - 19981209600000*alpha)/53687091200000
certified lower bound:
  759193683271/268435456000000 > 0
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed auxiliary cell. There is no fixed-selector failing
vertex, frequency slab, Bernstein coefficient, rank-114 selector use, or
subdivision to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N25`
box:

| vertices | lower endpoint bound | endpoint consequence |
|---|---:|---|
| `k1,k4` | `727/1000` | `F_i(0)>0` |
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N25_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
h1 in [23/1000,4817457/102400000],
h2 in [4817457/102400000,alpha],
h3,h4 in [23/1000,alpha],
h5 in [0,23/1000],
closed-box pattern (Mid,Hi,NotLo,NotLo,Lo),
accepted deterministic first-high/first-low overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the full closed auxiliary
cell. On that closed cell, all four accepted Kharitonov vertices are Hurwitz
and the same fixed exact-order-five numerator `(s+1)^5` gives strict
all-frequency `SPR5` positivity on all four vertices. The fixed-`b`
Kharitonov bridge packet supplies the local interval-family step for this
supplied numerator.

- Overlap priority and checksum:

```text
rank_314_cell: N25 only
local_packet_cell: N25
shell: (4817457/102400000, alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
cell_pattern: (Mid,Hi,NotLo,NotLo,Lo)
raw_owned_part: H<h1<G, h2>G, h3>H, h4>H, h5<H, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/all-large_or_adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h2_equals_G_priority: prior rational shell/all-large overlap
h3_equals_H_priority: lower-window/all-large_or_adjacent-cell
h4_equals_H_priority: lower-window/all-large_or_adjacent-cell
h5_equals_H_priority: lower-window/all-large_or_adjacent-cell
alpha_faces_priority: alpha-exterior bookkeeping
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector:
  s^5+255s^4+1000s^3+1000s^2+beta s+963/125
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
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N25` algebraic mixed-collar cell at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N25` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N25_certificate_1.md
