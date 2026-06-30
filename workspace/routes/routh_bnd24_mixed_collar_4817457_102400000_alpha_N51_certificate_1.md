# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 323
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N51_certificate_1.md`
- Existing same-algebraic-batch format and overlap references:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N35_certificate_1.md`,
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N41_certificate_1.md`, and
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N43_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 323 for algebraic
  mixed-collar selected `BND_(2,4)` cell `N51`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N51_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route file was edited. This
assigned route artifact is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 323
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)

cell N51 closed box:
  h1 in [0,H],
  h2,h3,h4 in [0,G],
  h5 in [G,alpha]

closed-cell pattern:
  (Lo,NotHi,NotHi,NotHi,Hi)

raw owned interior:
  h1 < H,
  h2,h3,h4 < G,
  h5 > G,
  and all h_j < alpha.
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
h1 = H x1,
h2 = G x2,
h3 = G x3,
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

The fixed exact-order-five selector passed on the full closed ambient `N51`
box. Therefore the exact rank-114 algebraic selector from
`routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
was not used, no adaptive selector was used, and no exact subdivision was
used.

- Constraints:
  - The selected-leaf priority inequalities and four-vertex Hurwitz
    inequalities were checked on the full closed height box by exact
    tensor-Bernstein bounds over `Q(alpha)`.
  - All-frequency positivity was checked for the fixed selector on all four
    accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the source-theorem bridge from the
    four supplied vertices to the interval family for this local cell.
- Boundary cases:
  - The closed face `h1=H` is certified only as auxiliary closed-face evidence
    and assigned to lower-window/adjacent-cell priority.
  - The closed faces `h2=G`, `h3=G`, `h4=G`, and `h5=G` are certified only as
    auxiliary closed-face evidence and assigned to the prior rational
    shell/all-large overlap as appropriate.
  - The face `h5=alpha` is certified only as auxiliary local face evidence and
    assigned to alpha-exterior bookkeeping.
  - The zero faces, the frequency endpoint `t=0`, and compactified infinity
    are included in the closed certificate.

## Exhaustiveness
- Argument:
  - This packet certifies Hurwitz positivity and fixed-selector all-frequency
    positivity on the full closed ambient `N51` box. Therefore it certifies
    the selected contribution `N51 cap {S_24<=0}` as a subset of that box.
  - The first eight selected-leaf priority tests are strictly positive on the
    full closed ambient box.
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
  - NONE inside the declared closed `N51` selected contribution, subject to
    the overlap convention above.
  - Other final-batch algebraic mixed-collar cells, alpha-exterior pieces,
    off-chart `BND_(2,4)` residuals, other leaves, the 46-leaf atlas, final
    assembly, and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` via
    `uv run python -B -`.
  - Algebraic coefficients were represented as cubic elements of `Q(alpha)`
    modulo
    `256 alpha^4+4608 alpha^3+65696 alpha^2+251440 alpha-11975=0`.
  - Signs were certified by exact rational interval evaluation on the
    isolating interval for `alpha`, refining the interval only when needed.
    Zero was accepted only for the exact zero cubic representative.
- Representative checks:
  - Hurwitz determinants and `F_SPR5(t)` use the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The exact frequency compactification is
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u))`.
  - The same fixed numerator `(s+1)^5` is used for all four accepted vertices.
- Reproducibility notes:
  - Tensor-Bernstein lower bounds below are exact rational lower bounds from
    the algebraic sign certificates.
  - The power-to-Bernstein conversion used
    `x^a = sum_{b>=a} prod_j binom(b_j,a_j)/binom(d_j,a_j) B_{b,d}(x)`.
  - For fixed `b`, all-frequency positivity is checked at all 32 height
    corners on each compactified frequency slab.
  - No numerical root finder, floating SDP, sampled-frequency check,
    WSPR-only evidence, pairwise segment evidence, theorem proof, or black-box
    proof substitute is used.

### Selected-Leaf Ledger

The first eight priority tests are strictly positive on the full closed
ambient `N51` box. The table records coefficient counts in the tensor
Bernstein expansion and a certified lower bound for the least coefficient.

| test | coefficient signs | certified lower bound |
|---|---:|---:|
| `S_11` | `2 > 0` | `3227/500` |
| `S_12` | `8 > 0` | `3294920143/51200000` |
| `S_13` | `72 > 0` | `92052589502539/128000000000` |
| `S_14` | `243 > 0` | `9626828834393050758512879/5242880000000000000000` |
| `S_15` | `324 > 0` | `602945748411039993632266816331003/1342177280000000000000000000000` |
| `S_21` | `2 > 0` | `23/2` |
| `S_22` | `8 > 0` | `589102543/8192000` |
| `S_23` | `72 > 0` | `352231772241230627577/5242880000000000000` |

The selected inequality slot is mixed, so this is a nonempty selected
contribution, not a whole-selected ambient box:

```text
S_24 tensor-Bernstein signs:
  27 coefficients > 0,
  216 coefficients < 0,
  0 coefficients = 0.

positive S_24 coefficient certified lower bound:
  > 74624600131251583/262144000000000000

negative S_24 coefficient certified upper bound:
  < -212159396570346123/167772160000000000
```

Owned strict selected witness:

```text
x=(1/2,1/2,1/2,1/2,1/2),

h1=23/2000,
h2=h3=h4=4817457/204800000,
h5=(G+alpha)/2.
```

This point has `h1<H`, `h2,h3,h4<G`, `h5>G`, and all coordinates below
`alpha`. At this point,

```text
S_24(k2)
= -360467893760400814757121/
    83886080000000000000000
   -18557302367008659092027/
    83886080000000000000 alpha
   -1/2 alpha^2

< -126320424462668906585028305739/
   8589934592000000000000000000 < 0.
```

Thus the raw `N51` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N51` box.
All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `3727/1000, 3485742543/102400000, 96415789502539/256000000000, 11604850355182849312112879/10485760000000000000000, 2088366594922999542689352128331003/2684354560000000000000000000000` |
| `k2` | `25/4, 640302543/16384000, 558273963562267427577/10485760000000000000, 26382714902920766905843113223/5368709120000000000000000000, 8760212768596202783769985301026391389/1374389534720000000000000000000000000` |
| `k3` | `25/4, 565/8, 4072015922540053151/10485760000000000, 1749573538257429661859971815223/5368709120000000000000000000, 580934771339396816740243197403967777389/1374389534720000000000000000000000000` |
| `k4` | `3727/1000, 1559563880761/102400000000, 10866190072863347/102400000000000, 647622879214221556865064934911/1073741824000000000000000000, 291359635197983051023474242468447552873/687194767360000000000000000000000000` |

The all-large high-corner algebraic boundary zero does not occur as an owned
raw point in this mixed cell because `h1<=H<alpha` and `h2,h3,h4<=G<alpha`.
All four accepted vertices are Hurwitz throughout the closed ambient cell.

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
| `k1` | `242751993/512000000, 1617012371/1310720000, 10331236659273/6710886400000, 599433777/335544320, 13002790596907/6710886400000, 423287633403111/214748364800000, 1617617457/819200000, 36277666859/32768000000, 988462543/2048000000` |
| `k2` | `24569529713/32768000000, 15008283683271/33554432000000, 8373945607/41943040000, 1469667760229/33554432000000, 9623334913897/1073741824000000, 104043291729233/34359738368000000, 139172911317/53687091200000, 19874859/4096000000, 5758207973/6553600000` |
| `k3` | `5022244581/32768000000, 5080482293/32768000000, 7510299629271/33554432000000, 677502583/1677721600, 22138667576309/33554432000000, 864177708421897/1073741824000000, 30211791702650513/34359738368000000, 3908049429/4096000000, 1` |
| `k4` | `179956357/256000000, 11830833470073/6710886400000, 66365603157/41943040000, 8868990633691/6710886400000, 252376758701511/214748364800000, 7561839832664383/6871947673600000, 839982543/819200000, 9088064927/32768000000, 9108619439/32768000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 2:

hat F coefficient =
  484945901847/53687091200000 - 71775/524288 alpha

>= 139172911317/53687091200000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_{i5}b5=a_{i5}` for the fixed selector. On the closed
`N51` box:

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

- The `H`-threshold face `h1=H` is certificate evidence only for this packet
  and is assigned to lower-window/adjacent-cell priority. The raw owned part
  has `h1<H`.
- The `G` faces `h2=G`, `h3=G`, `h4=G`, and `h5=G` are certificate evidence
  only here and are assigned to the prior rational shell/all-large overlap as
  appropriate. The raw owned part has `h2,h3,h4<G` and `h5>G`.
- The alpha face `h5=alpha` is certificate evidence only here and is assigned
  to alpha-exterior bookkeeping. The raw owned part has all `h_j<alpha`.
- The zero faces are included in the closed certificate and create no conflict
  with the stated overlap priorities.
- Certification is on the full closed ambient box for convenience; new local
  ownership is only the raw interior displayed in the finite-universe ledger.

### Checksum Ledger

```text
rank_323_cell: N51 only
local_packet_cell: N51
newly_certified_cells: N51
algebraic_mixed_collar_shell: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256h^4+4608h^3+65696h^2+251440h-11975
alpha_isolating_interval: (4817457/102400000,12043643/256000000)
closed_cell_pattern: (Lo,NotHi,NotHi,NotHi,Hi)
raw_owned_part: h1<23/1000, h2<4817457/102400000, h3<4817457/102400000, h4<4817457/102400000, h5>4817457/102400000, all h_j<alpha
closed_box_certified: 1
h1_equals_H_priority: lower-window/adjacent-cell
h2_equals_G_priority: prior rational shell/all-large overlap
h3_equals_G_priority: prior rational shell/all-large overlap
h4_equals_G_priority: prior rational shell/all-large overlap
h5_equals_G_priority: prior rational shell/all-large overlap
h5_equals_alpha_priority: alpha-exterior bookkeeping
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
rank_114_algebraic_selector_tested: 0
exact_subdivision_used: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
adaptive_selector_count: 0
selected_BND24_whole_closed_cell: no
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
selected_priority_tests_certified_strict_positive: 8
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N51_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported: for the single local cell

```text
r=1/4,
H=23/1000,
G=4817457/102400000,
alpha as above,
h1 in [0,H],
h2,h3,h4 in [0,G],
h5 in [G,alpha],
closed-box pattern (Lo,NotHi,NotHi,NotHi,Hi),
accepted deterministic first-high/first-low and alpha-face overlap convention,
```

the selected `BND_(2,4)` contribution is nonempty. On the full closed ambient
cell, all first-eight selected-leaf priority tests are strictly positive, all
four accepted Kharitonov vertices are Hurwitz, and the fixed exact-order-five
numerator `(s+1)^5` gives strict all-frequency `SPR5` positivity on all four
vertices, including `t=0` and infinity. The fixed-`b` Kharitonov bridge packet
supplies the local interval-family step for this supplied numerator.

- Remaining proof obligations:
  - The other final-batch algebraic mixed-collar cells `N45`, `N52`, `N53`,
    and `N54`, and any algebraic mixed-collar checksum summary.
  - Alpha-exterior bookkeeping and off-chart `BND_(2,4)` residuals.
  - Other top-level boundary-sector leaves.
  - Complete 46-leaf atlas coverage.
  - Final assembly and any terminal proof or obstruction for the original
    fifth-order interval-family target.

Local/non-terminal status: this artifact certifies only the `N51`
mixed-below-alpha collar cell at `r=1/4`. It is not a theorem proof, not a
counterexample, not an obstruction, not a global `BND_(2,4)` cover, not a
46-leaf atlas cover, and not a branch exhaustion claim.

## Recommendation

PASS_AUDIT for this local/non-terminal single-cell certificate only.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N51_certificate_1.md
