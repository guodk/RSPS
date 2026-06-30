# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`, especially row 313
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N24_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user dispatch and `STATUS.md` row 313 for algebraic mixed-collar `BND_(2,4)` sidecar cell `N24`
- Computation artifacts: the route packets listed above and the exact `Q(alpha)` replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N24_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, log, problem file,
sketch file, verifier artifact, or unrelated route artifact was edited. This
assigned output file is the only file written by this audit.

## Finite Universe
- Parameters:

```text
top-level leaf under test: selected BND_(2,4)
rank/task: 313
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
cell N24 closed box:
  h1 in [H,G],
  h2 in [G,alpha],
  h3 in [H,alpha],
  h4 in [0,H],
  h5 in [0,alpha]
raw ownership:
  H < h1 < G, h2 > G, h3 > H, h4 < H,
  and all coordinates below alpha
closed-cell pattern:
  (Mid,Hi,NotLo,Lo,Free)
```

Exact root isolation facts:

```text
P(G)
= -159978825108230087861371199/
   429496729600000000000000000000 < 0,

P(12043643/256000000)
= 2193571242478752803743679601/
   16777216000000000000000000000000 > 0,

P'(z)=1024z^3+13824z^2+131392z+251440 > 0 for z>=0.
```

The replay also used the rational interior point

```text
M=48174571/1024000000,
P(M)
= -519117006775638682241427210319/
   4294967296000000000000000000000000 < 0,
```

so `G<M<alpha`.

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = H + (G-H) x1,
h2 = G + (alpha-G) x2,
h3 = H + (alpha-H) x3,
h4 = H x4,
h5 = alpha x5,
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

Fixed exact-order-five selector tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector passed on the full closed ambient `N24` box. Therefore the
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
  - The faces `h1=G` and `h2=G` are certified as closed-face bounds but are
    assigned to the prior rational shell/all-large overlap as appropriate.
  - The threshold faces `h1=H`, `h3=H`, and `h4=H` are certified as closed-face
    bounds but are assigned to lower-window/adjacent-cell priority.
  - Any face with some `h_j=alpha` is certified only as auxiliary local face
    evidence and assigned to alpha-exterior bookkeeping. This packet makes no
    alpha-exterior coverage claim.
  - The frequency endpoint `t=0` and compactified infinity are included in the
    endpoint/infinity ledger below.

## Exhaustiveness
- Argument:
  - This packet certifies the single deterministic algebraic sidecar cell
    `N24` only.
  - Certification is on the full closed height box above. Hence it covers the
    selected contribution `N24 cap {S_24<=0}` and the closed overlap faces
    under the stated priority convention.
  - The first eight priority tests are strictly positive on the full closed
    box, so the selected contribution inside this cell is exactly the part
    with `S_24<=0`.
  - The selected contribution is nonempty by the strict raw-owned witness in
    the selected-leaf ledger.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus all-frequency positivity is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on each declared
    compactified-frequency slab.
- Symmetry or quotient reductions:
  - No coordinate symmetry or cell quotient is used.
  - The only frequency reductions are the accepted `omega -> t=omega^2` and
    `u=t/(1+t)` compactification.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` contribution of the declared closed
    `N24` box and overlap convention.
  - The nonselected part of the ambient closed box is not claimed as a
    `BND_(2,4)` contribution.
  - Other algebraic mixed-collar sidecar cells, alpha-exterior bookkeeping,
    off-chart `BND_(2,4)` regions, the full 46-leaf atlas, final assembly, and
    the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` and
    sparse polynomial dictionaries over `Q(alpha)` reduced modulo
    `P(alpha)=0`, run as `uv run python -B -`.
  - Algebraic signs were certified by exact rational interval evaluation on
    the isolating interval for `alpha`, refined only until the sign separated.
    Zero was accepted only for the exact zero representative.
  - Tensor-Bernstein bounds were computed on the unit height box; frequency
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
    `N24` packet and then rerun with the algebraic endpoint `alpha` and the
    mixed `N24` height intervals listed above.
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

The table gives exact certified lower bounds for the first eight priority
tests on the full closed algebraic `N24` box. All are strictly positive.

| test | certified lower bound |
|---|---:|
| `S_11` | `327982543/51200000` |
| `S_12` | `336200896817173151/5242880000000000` |
| `S_13` | `3766712853165936691123/5242880000000000000` |
| `S_14` | `24319399833160364099576095579/13421772800000000000000000` |
| `S_15` | `194056043950328480136621621452917497/429496729600000000000000000000000` |
| `S_21` | `5773/500` |
| `S_22` | `9251554227461/128000000000` |
| `S_23` | `36101979620782122609058193/536870912000000000000000` |

The full closed ambient box is not wholly selected. The exact Bernstein replay
for `S_24` found `3` positive and `240` negative coefficients. Certified
envelope:

```text
min(S_24 Bernstein coefficients)
< -38331142954647807318331394638718099/
   858993459200000000000000000000000 < 0,

max(S_24 Bernstein coefficients)
> 8661711004805069343/4194304000000000000 > 0.
```

The selected contribution is nonempty. At the raw-owned point

```text
h=(7172657/204800000,
   48174571/1024000000,
   48174571/1024000000,
   23/2000,
   48174571/1024000000),
```

one has `H<h1<G`, `h2>G`, `h3>H`, `h4<H`, and all coordinates below `alpha`.
At this point,

```text
S_24(k2)
= -3981798659705775712264089399343197027/
   109951162777600000000000000000000000 < 0.
```

Thus the raw `N24` cell has a genuine selected `BND_(2,4)` contribution.

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed algebraic
`N24` box. All entries are strictly positive.

| vertex | lower bounds for `Delta1,...,Delta5` |
|---|---:|
| `k1` | `379182543/102400000, 355615043018773151/10485760000000000, 3944646442243963266623/10485760000000000000, 29375118315255621320376095579/26843545600000000000000000, 2688534846775492861944610408041751889/3435973836800000000000000000000000` |
| `k2` | `6273/1000, 10054498227461/256000000000, 57296912566311449180578193/1073741824000000000000000, 7760861789035927111699159761281901/1717986918400000000000000000000000, 644235529787658058243438057600086373/109951162777600000000000000000000000` |
| `k3` | `6273/1000, 7294015107761/102400000000, 10258599633367949007077/26214400000000000000, 569544529173622966042802536041665901/1717986918400000000000000000000000, 738725143049800633231261233279608504527/1717986918400000000000000000000000000` |
| `k4` | `379182543/102400000, 394550474337075851/26214400000000000, 5524530330291067747261/52428800000000000000, 15949511793365778765480095579/26843545600000000000000000, 92337934014377373405074282910465531/219902325555200000000000000000000` |

Unlike the all-large high-corner algebraic residual, this `N24` sidecar has no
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
    + a5 b5,
```

with

```text
b0=1, b1=5, b2=10, b3=10, b4=5, b5=1.
```

All `4*32*9*6 = 6912` compactified Bernstein coefficients are strictly
positive. The table lists certified lower bounds for each vertex/slab row, in
the slab order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `1229149071/2560000000, 20013533071/16384000000, 205124705207/134217728000, 74653021113/41943040000, 13004540274307/6710886400000, 3391881398307/1717986918400, 1622327857/819200000, 4547956357/4096000000, 9733812187/20480000000` |
| `k2` | `3075607213/4096000000, 7488538612263/16777216000000, 41500389401/209715200000, 288659394427/6710886400000, 9215215297987/1073741824000000, 97569730499867/34359738368000000, 26473907749859/10737418240000000, 19874857/4096000000, 14472599213/16384000000` |
| `k3` | `5154349991/32768000000, 25746056813/163840000000, 7483214789401/33554432000000, 4217530027/10485760000, 2769044841007/4194304000000, 54118852092007/67108864000000, 946517284416727/1073741824000000, 979956357/1024000000, 1` |
| `k4` | `179956357/256000000, 94040061979/53687091200, 165207447213/104857600000, 22156819807807/16777216000000, 5052957823071/4294967296000, 18941443880708299/17179869184000000, 2105844357/2048000000, 9034751717/32768000000, 44882570033/163840000000` |

Global strict compactified lower bound:

```text
vertex k2, slab [31/64,1/2], height corner (1,1,1,1,1),
Bernstein coefficient index 1:
hat F >= 26473907749859/10737418240000000 > 0.
```

Therefore `F_SPR5(t)>0` for every `t>=0` on all four accepted vertices
throughout the closed ambient cell. There is no fixed-selector failing vertex,
frequency slab, Bernstein coefficient, rank-114 selector use, or subdivision
to report.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N24`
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

### Overlap Priority And Checksum

Overlap priority:
- The shared face `h1=G=4817457/102400000` is assigned to the prior rational
  shell/all-large overlap or adjacent-cell priority. This packet certifies
  the face but does not claim new raw ownership there.
- The shared face `h2=G=4817457/102400000` is assigned to the prior rational
  shell/all-large overlap as appropriate. This packet certifies the face but
  does not claim new raw ownership there.
- The threshold faces `h1=H=23/1000`, `h3=H=23/1000`, and `h4=H=23/1000` are
  certificate faces, not new raw ownership. They are assigned to lower-window
  or adjacent deterministic mixed-cell priority under the accepted overlap
  convention.
- Any face with some `h_j=alpha` is certified here only as auxiliary local
  face evidence. Raw ownership remains below `alpha`, and alpha faces are
  assigned to alpha-exterior bookkeeping.
- The raw owned part is `H<h1<G`, `h2>G`, `h3>H`, `h4<H`, and `h_j<alpha` for
  every coordinate inside the displayed closed box.

Checksum:

```text
rank_313_cell: N24 only
local_packet_cell: N24
algebraic_mixed_collar: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256z^4+4608z^3+65696z^2+251440z-11975
closed_cell_pattern: (Mid,Hi,NotLo,Lo,Free)
raw_owned_pattern: H<h1<G, h2>G, h3>H, h4<H, all h_j<alpha
closed_box_certified: 1
h1_equals_G_priority: prior rational shell/all-large or adjacent-cell overlap
h2_equals_G_priority: prior rational shell/all-large overlap
threshold_faces_priority: lower-window/adjacent-cell priority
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N24_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported:
  - Local/non-terminal single-cell certificate for the selected contribution
    of algebraic mixed-collar sidecar cell `N24` under the accepted overlap
    convention.
  - On the full displayed closed box, all earlier selected-leaf priority tests
    are strictly positive, the selected contribution is nonempty by an exact
    raw-owned `S_24<0` witness, the four accepted Kharitonov vertices are
    Hurwitz, and the fixed exact-order-five numerator `(s+1)^5` gives strict
    all-frequency `SPR5` positivity on all four vertices.
  - The fixed-`b` Kharitonov bridge packet supports the local interval-family
    step for this supplied numerator on this cell.
- Remaining proof obligations:
  - This packet does not close the algebraic mixed collar
    `(4817457/102400000,alpha)`. Other sidecar cells remain separate
    obligations.
  - Alpha-exterior bookkeeping, off-chart `BND_(2,4)` regions, full top-level
    `BND_(2,4)` coverage, full 46-leaf atlas coverage, final assembly, and the
    original fifth-order target proof remain open.
  - No counterexample, obstruction, global cover, or branch exhaustion is
    claimed here.

## Recommendation
PASS_AUDIT for this local/non-terminal algebraic single-cell certificate only.

Local/non-terminal status: this artifact certifies only the selected
contribution of `N24` in the algebraic mixed collar
`(4817457/102400000,alpha)` at `r=1/4`. It is not a full shell cover, not a
top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof,
not a counterexample, not an obstruction, and not branch exhaustion.

NEEDS_MORE_EVIDENCE remains for the rest of the algebraic sidecar cells, the
full top-level `BND_(2,4)` cover, the global boundary-sector manifest, the
46-leaf atlas, final assembly, and the original target.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N24_certificate_1.md
