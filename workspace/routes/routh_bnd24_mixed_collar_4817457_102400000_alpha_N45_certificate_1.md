# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, including row 322
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N45_certificate_1.md`
- Nearby algebraic sidecar packets for format and overlap convention:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N34_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`,
  and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`

Filled computation-audit paths:
- Problem file:
  `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 322 for algebraic
  mixed-below-alpha selected `BND_(2,4)` cell `N45`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N45_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, log file, verifier artifact, or unrelated route artifact was edited.
This assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 322
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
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

Certified local cell:

```text
cell N45 closed box:
  h1,h2,h3 in [H,G],
  h4 in [G,alpha],
  h5 in [0,H]

closed-cell pattern:
  (Mid,Mid,Mid,Hi,Lo)

raw owned interior:
  H < h1,h2,h3 < G,
  h4 > G,
  h5 < H,
  all h_j < alpha.
```

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H)x1
   = 23/1000 + (2462257/102400000)x1,
h2 = H + (G-H)x2
   = 23/1000 + (2462257/102400000)x2,
h3 = H + (G-H)x3
   = 23/1000 + (2462257/102400000)x3,
h4 = G + (alpha-G)x4,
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

The fixed exact-order-five selector passed on the full closed ambient `N45`
box. Therefore the exact rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was used.

- Constraints:
  - Selected-leaf priority inequalities are certified on the full closed
    ambient `N45` box by exact tensor-Bernstein signs over `Q(alpha)`.
  - Hurwitz determinant inequalities are certified on the full closed ambient
    box for all four accepted Kharitonov vertices.
  - All-frequency `SPR5` positivity is certified for the fixed numerator
    `(s+1)^5` using the audited compactified `F_SPR5(t)` encoding.
- Boundary cases:
  - The faces `h1=H`, `h2=H`, `h3=H`, and `h5=H` are certified here as
    auxiliary faces and assigned to lower-window or adjacent-cell priority.
  - The faces `h1=G`, `h2=G`, `h3=G`, and `h4=G` are certified here as
    auxiliary faces and assigned to the prior rational shell/all-large overlap.
  - The face `h4=alpha` is certified here as auxiliary closed-face evidence
    and assigned to alpha-exterior bookkeeping; it is not new raw ownership
    for this packet.
  - The face `h5=0`, the endpoint frequency `t=0`, and compactified infinity
    are included in the closed certificate.

## Exhaustiveness
- Argument:
  - This packet certifies exactly the single local cell `N45` with the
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
  - NONE inside the declared closed `N45` box and overlap convention.
  - Other algebraic mixed-below-alpha cells, alpha-exterior bookkeeping,
    non-`BND_(2,4)` leaves, the full top-level `BND_(2,4)` cover, the
    46-leaf atlas, final assembly, and the original fifth-order
    interval-family target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic was run inline with `uv run python -B -u -` using
    Python standard-library `fractions.Fraction`.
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
  - The selected-leaf ledger places the whole closed `N45` box in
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

The table gives exact tensor-Bernstein sign counts on the full closed `N45`
box. The displayed rational numbers are certified lower bounds for positive
tests and a certified upper bound for the negative selected slot.

| test | coefficients | certified sign bound |
|---|---:|---:|
| `S_11` | `2 positive, 0 zero, 0 negative` | `>= 327982543/51200000 > 0` |
| `S_12` | `8 positive, 0 zero, 0 negative` | `>= 3274094257489/51200000000 > 0` |
| `S_13` | `72 positive, 0 zero, 0 negative` | `>= 385350190750510163966062993/536870912000000000000000 > 0` |
| `S_14` | `243 positive, 0 zero, 0 negative` | `>= 615573230882440424597012205987825799/343597383680000000000000000000000 > 0` |
| `S_15` | `324 positive, 0 zero, 0 negative` | `>= 170481427947557157294496457465028456373/343597383680000000000000000000000000 > 0` |
| `S_21` | `2 positive, 0 zero, 0 negative` | `>= 5773/500 > 0` |
| `S_22` | `8 positive, 0 zero, 0 negative` | `>= 3700621692239/51200000000 > 0` |
| `S_23` | `72 positive, 0 zero, 0 negative` | `>= 175390994808319619884053151/2684354560000000000000000 > 0` |
| `S_24` | `0 positive, 0 zero, 243 negative` | `<= -29032320116171059367521/5242880000000000000000 < 0` |

Consequently the first LOW slot is exactly `(2,4)` throughout the closed
ambient `N45` cell. A strict raw-owned witness is

```text
h1=h2=h3=(H+G)/2=7172657/204800000,
h4=(G+alpha)/2,
h5=23/2000.
```

This witness satisfies `H<h1,h2,h3<G`, `h4>G`, `h5<H`, and all coordinates
below `alpha`; the whole-box selected-slot ledger already gives `S_24(k2)<0`
at this point.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified rational lower bounds for
the exact tensor-Bernstein coefficients of
`Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N45` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `379182543/102400000, 3463685528989/102400000000, 403522787654716172286062993/1073741824000000000000000, 744729786427317246711972962083825799/687194767360000000000000000000000, 545991181136009045608365306506941355873/687194767360000000000000000000000000` |
| `k2` | `6273/1000, 4021799292239/102400000000, 281365659563738026540053151/5368709120000000000000000, 7187810050205772247718549237749093/1374389534720000000000000000000000, 9150082193911948071345713179654595389/1374389534720000000000000000000000000` |
| `k3` | `6273/1000, 71079779/1000000, 4111063851819413151/10485760000000000, 475422452250332029905020805365749093/1374389534720000000000000000000000, 605212781714672674069091485230598595389/1374389534720000000000000000000000000` |
| `k4` | `379182543/102400000, 157820189831146849/10485760000000000, 282209911597567290990581093/2684354560000000000000000, 409028272386340514346965653763185799/687194767360000000000000000000000, 298135659004908488049445574614826155873/687194767360000000000000000000000000` |

All entries are strictly positive. The rank-114 all-large high-corner Hurwitz
boundary zero does not occur as an owned raw point in this mixed cell because
`h1,h2,h3<=G<alpha` and `h5<=H<alpha`.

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

Every compactified Bernstein coefficient for all four vertices, all
32 height corners, and all 9 slabs was strictly positive:

```text
4 vertices * 32 height corners * 9 slabs * 6 degree-five coefficients
= 6912 positive algebraic Bernstein coefficients.
```

There were no zero or negative compactified Bernstein coefficients. The table
lists certified lower bounds for each vertex/slab row, in the slab order
displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `983319257/2048000000, 39916264571/32768000000, 2049757386519/1342177280000, 14940624531/8388608000, 13022642344909/6710886400000, 16984631186289/8589934592000, 1624683057/819200000, 7271484487/6553600000, 38922937469/81920000000` |
| `k2` | `5023422829/6553600000, 613774134717/1342177280000, 8570926189/41943040000, 1537035119363/33554432000000, 422974286719/42949672960000, 118136070584399/34359738368000000, 3795969071139/1342177280000000, 19874859/4096000000, 28908264577/32768000000` |
| `k3` | `26687067451/163840000000, 5375953151/32768000000, 310292530951/1342177280000, 3445600763/8388608000, 896535708569/1342177280000, 34933964713621/42949672960000, 6101897092157473/6871947673600000, 788782543/819200000, 1` |
| `k4` | `727/1000, 470647798057/268435456000, 66046045029/41943040000, 44236854129683/33554432000000, 50412165504543/42949672960000, 37783555376722319/34359738368000000, 4199377429/4096000000, 9010129157/32768000000, 44857947513/163840000000` |

Least certified lower bounds by vertex:

| vertex | least certified lower bound | location |
|---|---:|---|
| `k1` | `38922937469/81920000000` | bits `(1,1,1,1,0)`, slab `[3/4,1]`, Bernstein index `3` |
| `k2` | `3795969071139/1342177280000000` | bits `(1,1,1,1,1)`, slab `[31/64,1/2]`, Bernstein index `2` |
| `k3` | `26687067451/163840000000` | bits `(1,1,1,1,1)`, slab `[0,1/4]`, Bernstein index `4` |
| `k4` | `44857947513/163840000000` | bits `(1,1,1,1,1)`, slab `[3/4,1]`, Bernstein index `1` |

Global strict compactified lower bound:

```text
vertex: k2
slab: [31/64,1/2]
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
Bernstein coefficient index on the slab: 2
exact algebraic coefficient:
  2304927948877/268435456000000
  - 320861/2621440 alpha
certified lower bound:
  3795969071139/1342177280000000 > 0
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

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

- The `H`-threshold faces `h1=H`, `h2=H`, `h3=H`, and `h5=H` are certified
  but are assigned to lower-window or adjacent-cell priority. The raw owned
  part has `H<h1,h2,h3` and `h5<H`.
- The `G` faces `h1=G`, `h2=G`, `h3=G`, and `h4=G` are certified but assigned
  to the prior rational shell/all-large overlap at
  `G=4817457/102400000`. The raw owned part has `h1,h2,h3<G` and `h4>G`.
- The alpha face `h4=alpha` is certified as an auxiliary closed face and
  assigned to alpha-exterior bookkeeping. No other coordinate reaches `alpha`
  in this closed ambient box.
- The face `h5=0` is included in the closed certificate and creates no
  conflict with the stated overlap priorities.
- Certification is on the full closed ambient box for convenience; new local
  ownership is only the raw interior displayed in the finite-universe ledger.

### Checksum Ledger

```text
rank_322_cell: N45 only
local_packet_cell: N45
newly_certified_cells: N45
algebraic_mixed_collar_shell: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
closed_cell_pattern: (Mid,Mid,Mid,Hi,Lo)
raw_owned_pattern: H<h1,h2,h3<G, h4>G, h5<H, all h_j<alpha
closed_box_certified: 1
selected_BND24_whole_closed_cell: yes
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_H_priority: lower-window/adjacent-cell
h3_equals_H_priority: lower-window/adjacent-cell
h5_equals_H_priority: lower-window/adjacent-cell
h1_equals_G_priority: prior rational shell/all-large overlap
h2_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
h4_equals_G_priority: prior rational shell/all-large overlap
h4_equals_alpha_priority: alpha-exterior bookkeeping
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
rank_114_algebraic_selector:
  s^5+255s^4+1000s^3+1000s^2+beta s+963/125, beta in Q(alpha)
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N45_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
H=23/1000,
G=4817457/102400000,
alpha as above,
h1,h2,h3 in [H,G],
h4 in [G,alpha],
h5 in [0,H],
closed-box pattern (Mid,Mid,Mid,Hi,Lo),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` condition holds throughout the closed ambient cell.
On the full closed cell, all four accepted Kharitonov vertices are Hurwitz and
the fixed exact-order-five numerator `(s+1)^5` gives strict all-frequency
`SPR5` positivity on all four vertices, including `t=0` and infinity. The
fixed-`b` Kharitonov bridge packet supplies the local interval-family step for
this supplied numerator.

- Remaining proof obligations:
  - The other active final algebraic mixed-below-alpha cells `N51`, `N52`,
    `N53`, and `N54`.
  - Alpha-exterior bookkeeping and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this artifact certifies only the `N45`
mixed-below-alpha collar cell at `r=1/4`. It is not a theorem proof, not a
counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not a branch exhaustion claim.

## Recommendation

PASS_AUDIT for this local/non-terminal single-cell certificate only.

BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N45_FIXED_SELECTOR_CERT_FOUND
PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N45_certificate_1.md
