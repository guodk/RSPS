# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 315
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N31_certificate_1.md`
- First algebraic sidecar batch style/context:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N12_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N13_certificate_1.md`,
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N21_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 315 for algebraic mixed-collar `BND_(2,4)` sidecar cell `N31`
- Computation artifacts: the route packets listed above and the exact `Q(alpha)` replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N31_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route artifact was edited. This
assigned output file is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 315
r = 1/4
H = 23/1000
G = 4817457/102400000
P(h) = 256h^4+4608h^3+65696h^2+251440h-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
cell N31 closed box:
  h1 in [0,H],
  h2 in [0,G],
  h3 in [G,alpha],
  h4,h5 in [0,alpha]
raw ownership:
  h1 < H, h2 < G, h3 > G, and all coordinates below alpha
closed-cell pattern:
  (Lo,NotHi,Hi,Free,Free)
```

Root isolation data:

```text
P(G)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0

P'(h)=1024h^3+13824h^2+131392h+251440 > 0 for h>=0.
```

The exact replay also used the certified strict widths

```text
alpha-G > 1/1024000000 > 0,
12043643/256000000-alpha > 1/2048000000 > 0.
```

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = (23/1000) x1
h2 = (4817457/102400000) x2
h3 = G + (alpha-G) x3
h4 = alpha x4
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

Fixed exact-order-five numerator tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector passed on the full closed ambient `N31` box. The exact
rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was used.

Boundary cases:
- The face `h1=H` is certified as a closed-face bound but is assigned to
  lower-window/adjacent-cell priority, not to raw `N31` ownership.
- The faces `h2=G` and `h3=G` are certified as closed-face bounds but are
  assigned to the prior rational shell/all-large overlap as appropriate.
- Any face with some `h_j=alpha` is certified only as auxiliary local
  closed-face evidence and is assigned to alpha-exterior bookkeeping. This
  packet makes no alpha-exterior coverage claim.
- The frequency endpoint `t=0` and compactified infinity are included.

## Exhaustiveness
- Argument:
  - This packet certifies the single deterministic algebraic sidecar cell
    `N31` only.
  - Certification is on the full closed height box displayed above. Hence it
    covers the selected contribution `N31 cap {S_24<=0}` and the closed
    overlap faces under the stated priority convention.
  - The first eight priority tests are strictly positive on the full closed
    box, so the selected contribution inside this cell is exactly the part
    with `S_24<=0`.
  - The selected contribution is nonempty by the strict raw-owned witness in
    the selected-leaf ledger.
  - For fixed `b`, the compactified frequency numerator
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus all-frequency positivity is exhausted by the 32 height
    corners and exact degree-five Bernstein coefficients on each declared
    compactified-frequency slab.
- Symmetry or quotient reductions:
  - No height-variable symmetry or cell quotient is used.
  - The only reductions are the accepted even-frequency change
    `omega -> t=omega^2` and compactification `u=t/(1+t)`.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` contribution of the declared closed
    `N31` box and overlap convention.
  - The nonselected part of the ambient closed box is not claimed as a
    `BND_(2,4)` contribution.
  - Other algebraic mixed-collar sidecar cells, alpha-exterior bookkeeping,
    off-chart `BND_(2,4)` regions, the full 46-leaf atlas, final assembly,
    and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` and
    sparse polynomial dictionaries over `Q(alpha)` reduced modulo
    `P(alpha)=0`, run inline as `uv run python -B -u -`.
  - Algebraic signs were certified by exact rational interval evaluation on
    the isolating interval for `alpha`, refined only until the sign separated.
    Zero was accepted only for the exact zero representative.
  - Tensor-Bernstein bounds were computed on the unit height box. Frequency
    bounds used height corners and univariate Bernstein coefficients on the
    compactified slabs below.
- Representative checks:
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and an exact raw-owned `S_24<0` witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The replay implementation was calibrated against the preceding rational
    `N31` packet and the first algebraic sidecar packets, then rerun with the
    algebraic endpoint `alpha` and the `N31` height intervals listed above.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.

Compactification and frequency slabs:

```text
t=omega^2,  u=t/(1+t),
hat F_i(u)=(1-u)^5 F_i(u/(1-u)).

[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N31` box. The table records the exact tensor-Bernstein lower bound
for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `3227/500` |
| `S_12` | `8 > 0` | `8237300357/128000000` |
| `S_13` | `72 > 0` | `3781346789676370591/5242880000000000` |
| `S_14` | `243 > 0` | `60590548976904909043426555171/33554432000000000000000000` |
| `S_15` | `324 > 0` | `154935125075132764227461460821295879/343597383680000000000000000000000` |
| `S_21` | `2 > 0` | `23/2` |
| `S_22` | `8 > 0` | `14746833403/204800000` |
| `S_23` | `72 > 0` | `872843130545373980923/13107200000000000000` |

The full closed ambient box is not wholly selected. For `S_24`, the exact
tensor-Bernstein replay gives

```text
42 coefficients > 0,
201 coefficients < 0,
0 coefficients = 0.
```

A positive `S_24` coefficient is certified by

```text
8384633/320000
- 68401731/125000 alpha
- 17419/400 alpha^2
- alpha^3
> 6065851295218003726391293/
  16777216000000000000000000 > 0.
```

A negative `S_24` coefficient is certified by

```text
1491799702598154939/167772160000000000
- 4637545425836053151/20971520000000000 alpha
< -3246139481255491885457007/
  2147483648000000000000000 < 0.
```

The selected contribution is nonempty in the raw-owned part. At

```text
x1=x2=x3=x4=x5=1/2,
h1=23/2000,
h2=4817457/204800000,
h3=(G+alpha)/2,
h4=h5=alpha/2,
```

one has `h1<H`, `h2<G`, `h3>G`, and all coordinates below `alpha`. The exact
selected value is

```text
S_24(k2)
= 1150379465806482228243/83886080000000000000
 - 941639645092547/1638400000000 alpha
 - 29806947269589/819200000000 alpha^2
 - 1/4 alpha^3
< -115152117905061933433189661061/
   8589934592000000000000000000 < 0.
```

Thus the raw `N31` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N31` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `3727/1000, 8714356357/256000000, 3959816807877970591/10485760000000000, 73289773518125139098210555171/67108864000000000000000000, 536634250162472447732925059776815879/687194767360000000000000000000000` |
| `k2` | `25/4, 16026833403/409600000, 1387948608873565980923/26214400000000000000, 65956776860144733087733532923/13421772800000000000000000000, 21900528492477273968892857923157039289/3435973836800000000000000000000000000` |
| `k3` | `25/4, 7236817457/102400000, 25430829679783288551/65536000000000000, 4373933832315135200089388739023/13421772800000000000000000000, 1452336922168069417142024594327529443289/3435973836800000000000000000000000000` |
| `k4` | `3727/1000, 1559563880561/102400000000, 1114044650151047943657/10485760000000000000, 6301714263897855070689/10485760000000000000, 291866479854581926517348634845073351873/687194767360000000000000000000000000` |

Unlike the all-large high-corner algebraic residual, this `N31` sidecar has no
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

All `4*32*9*6 = 6912` compactified Bernstein coefficients are strictly
positive. The table lists certified lower bounds for each vertex/slab row, in
the slab order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `2427519927/5120000000, 4998967267/4096000000, 1026478465681/671088640000, 2987533971/1677721600, 12987962464261/6710886400000, 84617986920549/42949672960000, 1617617457/819200000, 4534708357/4096000000, 19769250857/40960000000` |
| `k2` | `3071191213/4096000000, 469008864743/1048576000000, 8373945589/41943040000, 1469667743219/33554432000000, 9623334367687/1073741824000000, 104043274512143/34359738368000000, 3479322116247/1342177280000000, 19874857/4096000000, 901225451/1024000000` |
| `k3` | `25111222803/163840000000, 203219291/1310720000, 7510299614751/33554432000000, 211719557/524288000, 691833361423/1048576000000, 13502776689283/16777216000000, 236029622605483/268435456000000, 977012357/1024000000, 1` |
| `k4` | `179956357/256000000, 2352876293643/1342177280000, 1033198911/655360000, 11067703124747/8388608000000, 12608952992673/10737418240000, 9448745481082421/8589934592000000, 2099956357/2048000000, 45440324601/163840000000, 9108619433/32768000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 2:
hat F >= 3479322116247/1342177280000000 > 1/500 > 0.
```

The exact algebraic coefficient behind this global minimum is

```text
5636422107081/268435456000000
- 1025553/2621440 alpha,
```

whose positivity is certified by the displayed rational lower bound. Therefore
`F_SPR5(t)>0` for every `t>=0` on all four accepted vertices throughout the
closed ambient cell. There is no fixed-selector failing vertex, frequency slab,
Bernstein coefficient, rank-114 selector use, or subdivision to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
`N31` box:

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

### Overlap Priority Ledger

- The face `h1=H=23/1000` is certificate evidence only for this packet and is
  assigned to lower-window/adjacent-cell priority.
- The faces `h2=G=4817457/102400000` and
  `h3=G=4817457/102400000` are certificate evidence only here and are assigned
  to the prior rational shell/all-large overlap as appropriate.
- Any face with some `h_j=alpha` is certificate evidence only here and is
  assigned to alpha-exterior bookkeeping.
- The raw owned part is `h1<23/1000`, `h2<4817457/102400000`,
  `h3>4817457/102400000`, and all `h_j<alpha` inside the displayed closed box.

### Checksum Ledger

```text
rank_315_cell: N31 only
local_packet_cell: N31
algebraic_mixed_collar: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
closed_cell_pattern: (Lo,NotHi,Hi,Free,Free)
raw_owned_pattern: h1<H, h2<G, h3>G, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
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
selected_priority_tests_certified_strict_positive: 8
frequency_slabs: 9
kharitonov_vertices: 4
height_corners_per_vertex_for_frequency_replay: 32
frequency_bernstein_coefficients_positive: 6912
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
global_46_leaf_full_certified_delta: 0
global_uncovered_remainder: not NONE
```

## Conclusion Mapping
- Computation result:

```text
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N31_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local sidecar cell

```text
r=1/4,
h1 in [0,23/1000],
h2 in [0,4817457/102400000],
h3 in [4817457/102400000,alpha],
h4,h5 in [0,alpha],
closed-box pattern (Lo,NotHi,Hi,Free,Free),
accepted deterministic overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all earlier selected-leaf priority tests are strictly positive, all four
accepted Kharitonov vertices are Hurwitz, and the same fixed exact-order-five
numerator `(s+1)^5` gives strict all-frequency `SPR5` positivity on all four
vertices. The fixed-`b` Kharitonov bridge packet supplies the local
interval-family step for this supplied numerator.

- Remaining proof obligations:
  - Other algebraic mixed-collar cells in `(4817457/102400000,alpha)`.
  - Local alpha-exterior and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this certificate covers only the single selected
`N31` algebraic mixed-collar sidecar cell at `r=1/4`. It is not a full
top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof,
not a counterexample, not an obstruction, not a global cover, and not branch
exhaustion.

## Recommendation

PASS_AUDIT for the declared local algebraic `N31` mixed-collar cell only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N31_certificate_1.md
