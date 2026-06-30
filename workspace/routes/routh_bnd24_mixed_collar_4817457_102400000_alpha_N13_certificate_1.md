# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_new_selector_algebraic_residual_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_algebraic_boundary_sign_ledger_after_4817457_102400000_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_6021821_128000000_4817457_102400000_N13_certificate_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the rank-308 local sidecar dispatch in `STATUS.md` for selected
  `BND_(2,4)` algebraic mixed-collar cell `N13`
- Computation artifacts: the route packets listed above and the exact
  `Q(alpha)` replay ledgers below
- Output file:
  `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N13_certificate_1.md`

No subagents were spawned. No `proof.tex`, `STATUS.md`, problem file, sketch
file, verifier artifact, log file, or unrelated route artifact was edited.
This assigned output file is the only file written by this audit.

## Finite Universe
- Parameters:

```text
rank = 308
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 4817457/102400000
P(z)=256z^4+4608z^3+65696z^2+251440z-11975
alpha = the unique root of P in
        (4817457/102400000, 12043643/256000000)
cell N13 closed box:
  h1 in [G,alpha], h2 in [H,alpha], h3 in [0,H],
  h4,h5 in [0,alpha]
raw ownership:
  h1 > G, h2 > H, h3 < H, and all coordinates < alpha
closed-cell pattern:
  (Hi,NotLo,Lo,Free,Free)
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

Normalized replay coordinates over `Q(alpha)`:

```text
h1 = G + (alpha-G) x1,
h2 = H + (alpha-H) x2,
h3 = H x3,
h4 = alpha x4,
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

Fixed exact-order-five numerator tested first and used:

```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```

The fixed selector passed on the full closed cell. The exact rank-114
algebraic selector

```text
s^5+255s^4+1000s^3+1000s^2+beta s+963/125
```

was not used, and no exact subdivision was used.

- Constraints:
  - The selected-leaf priority inequalities and four-vertex Hurwitz
    inequalities were checked on the full closed height box by exact
    tensor-Bernstein bounds over `Q(alpha)`.
  - All-frequency positivity was checked for the fixed selector on all four
    accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the source-theorem bridge from
    the four supplied vertices to the interval family for this local cell.
- Boundary cases:
  - The lower high face `h1=G` is certified but assigned to prior rational
    shell/all-large overlap, not to new raw ownership here.
  - The threshold faces `h2=H` and `h3=H` are certified but assigned by the
    lower-window/all-large priority convention as appropriate.
  - Faces with some `h_j=alpha` are certified only as auxiliary local face
    evidence; raw ownership is below `alpha`, and alpha faces remain assigned
    to alpha-exterior bookkeeping.
  - `t=0` and compactified infinity are included in the frequency ledger.

## Exhaustiveness
- Argument:
  - This packet certifies the single deterministic algebraic cell `N13` only.
  - Certification is on the full closed height box above. Hence it covers the
    selected contribution `N13 cap {S_24<=0}` and the closed overlap faces
    under the stated priority convention.
  - The first eight priority tests are strictly positive on the full closed
    box, so the selected contribution inside this cell is exactly the part
    with `S_24<=0`.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Thus all-frequency positivity is exhausted by the 32 height
    corners and exact univariate Bernstein coefficients on each declared
    compactified-frequency slab.
- Symmetry or quotient reductions:
  - No coordinate symmetry is used. The only quotient/compactification
    reductions are `omega -> t=omega^2` and `u=t/(1+t)`.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` contribution of the declared closed
    `N13` box and overlap convention.
  - The nonselected part of the ambient closed box is not claimed as a
    `BND_(2,4)` contribution.
  - Other algebraic mixed-collar sidecar cells, alpha-exterior bookkeeping,
    off-chart `BND_(2,4)` regions, the full 46-leaf atlas, final assembly,
    and the original fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact arithmetic used Python standard-library `fractions.Fraction` and
    sparse polynomial dictionaries over `Q(alpha)` reduced modulo
    `P(alpha)=0`, run as `uv run python -B -u -`.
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
    `N13` packet and then rerun with the algebraic endpoint `alpha` and the
    mixed `N13` height intervals listed above.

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
tests on the full closed algebraic `N13` box. All are strictly positive.

| test | certified lower bound |
|---|---:|
| `S_11` | `819956357/128000000` |
| `S_12` | `8191391280211/128000000000` |
| `S_13` | `93755455921392942061/131072000000000000` |
| `S_14` | `383964999712577914639266909/214748364800000000000000` |
| `S_15` | `239805215979747015932651230530797/536870912000000000000000000000` |
| `S_21` | `593617457/51200000` |
| `S_22` | `951138931691724149/13107200000000000` |
| `S_23` | `561208543775285065717943293/8388608000000000000000000` |

The full closed ambient box is not wholly selected: the exact Bernstein replay
finds `S_24` coefficients with both signs. In particular, a positive
coefficient is

```text
828107349184891681/83886080000000000 > 0.
```

The selected contribution is nonempty. Put

```text
M=(G+12043643/256000000)/2=48174571/1024000000.
```

Since

```text
P(M)
= -519117006775638682241427210319/
   4294967296000000000000000000000000 < 0,
```

we have `G<M<alpha`. The raw-owned point

```text
h=(M,M,0,M,M)
```

satisfies `h1>G`, `h2>H`, `h3<H`, and all coordinates are below `alpha`.
At this point

```text
S_24(k2)
= -9442712866153390351683832165740789681/
   274877906944000000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists certified tensor-Bernstein lower
bounds for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed algebraic
`N13` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `947956357/256000000, 8665369458711/256000000000, 98195139740252974061/262144000000000000, 1161455997964340142869838769/1073741824000000000000000, 830590931560118310885251826830797/1073741824000000000000000000000` |
| `k2` | `644817457/102400000, 1033675566187724149/26214400000000000, 892177663061466000245943293/16777216000000000000000000, 5452445042322920435968597839/1073741824000000000000000000, 28288261488570367490572387917/4294967296000000000000000000` |
| `k3` | `644817457/102400000, 7307049014011/102400000000, 82394662777136172181/209715200000000000, 5561366872145253517689516903261/16777216000000000000000000000, 1846616444909564352160417488621/4294967296000000000000000000` |
| `k4` | `947956357/256000000, 158072324717546849/10485760000000000, 1761324500502300896914231293/16777216000000000000000000, 2549779929723886677534028979/4294967296000000000000000, 45049842726210110540252643/107374182400000000000000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed certificate box. Unlike the all-large high-corner
closure, this `N13` cell has no Hurwitz-boundary zero in the closed box.

### All-Frequency `SPR5` Ledger

For fixed `b=(s+1)^5`, the audited quintic formula is

```text
F_SPR5(t)
  = b0 t^5
    + (a1 b1 - a2 b0 - b2) t^4
    + (b4 - a1 b3 + a2 b2 - a3 b1 + a4 b0) t^3
    + (a1 b5 - a2 b4 + a3 b3 - a4 b2 + a5 b1) t^2
    + (-a3 b5 + a4 b4 - a5 b3) t
    + a5 b5.
```

The table lists certified compactified Bernstein lower bounds for `hat F_i`
on the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `243367557/512000000, 39847214423/32768000000, 2046915840229/1342177280000, 14913004473/8388608000, 12987854547403/6710886400000, 16936438787391/8589934592000, 1619972657/819200000, 1815489157/1638400000, 19492246921/40960000000` |
| `k2` | `1233936271/1638400000, 3775416858749/8388608000000, 10559766629/52428800000, 374785239263/8388608000000, 2517281455843/268435456000000, 27717364109003/8589934592000000, 908801827653/335544320000000, 2484357/512000000, 28983738133/32768000000` |
| `k3` | `1271565811/8192000000, 1288587497/8192000000, 1896872844149/8388608000000, 4258157269/10485760000, 1111263308011/1677721600000, 216775218945043/268435456000000, 303078729798371/343597383680000, 979956357/1024000000, 1` |
| `k4` | `179956357/256000000, 469496576513/268435456000, 329901032961/209715200000, 44213147533847/33554432000000, 50400923938683/42949672960000, 37781626336185467/34359738368000000, 4199912713/4096000000, 2258687927/8192000000, 11257576349/40960000000` |

Global strict compactified lower bound:

```text
908801827653/335544320000000 > 0.
```

The exact algebraic coefficient behind this global minimum is

```text
(69287459 - 1321858000*alpha)/2621440000,
```

whose positivity is certified by the displayed rational lower bound. Thus the
fixed selector has no exact failing vertex, frequency slab, or Bernstein
coefficient in this cell.

### Endpoint Ledger

At `t=0`, `F_i(0)=a_{i5} b5=a_{i5}` for the fixed selector. On the closed
algebraic `N13` box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[3/4-alpha, 3/4]` | `F_i(0) >= 3/4-alpha > 179956357/256000000 > 0` |
| `k2,k3` | `[5/4, 5/4+alpha]` | `F_i(0) >= 5/4 > 0` |

### Infinity Ledger

At compactified infinity:

```text
b0=1, so hat F_i(1)=1 for all four vertices.
```

Thus the numerator is exact order five and has a strict positive infinity
ledger.

### Overlap Priority Ledger

- The lower shared high face `h1=G=4817457/102400000` belongs first to the
  prior rational shell or all-large overlap. This packet certifies the face
  but does not claim new raw ownership there.
- The threshold faces `h2=H=23/1000` and `h3=H=23/1000` are certificate
  faces, not new raw ownership. They are assigned to lower-window/all-large
  priority as appropriate under the deterministic mixed-cell convention.
- Any face with some `h_j=alpha` is certified here only as auxiliary local
  face evidence. Raw ownership remains below `alpha`, and alpha faces are
  assigned to alpha-exterior bookkeeping.
- The raw owned part is `h1>4817457/102400000`, `h2>23/1000`, `h3<23/1000`,
  and `h_j<alpha` for every coordinate inside the displayed closed box.

### Checksum Ledger

```text
rank_308_cell: N13 only
local_packet_cell: N13
algebraic_mixed_collar: (4817457/102400000,alpha)
H: 23/1000
G: 4817457/102400000
alpha_polynomial: 256z^4+4608z^3+65696z^2+251440z-11975
closed_cell_pattern: (Hi,NotLo,Lo,Free,Free)
raw_owned_pattern: h1>G, h2>H, h3<H, all h_j<alpha
fixed_selector_tested: 1
fixed_selector_first_test_passed: 1
selector: (s+1)^5
rank_114_algebraic_selector_used: 0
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
BND24_MIXED_COLLAR_4817457_102400000_ALPHA_N13_FIXED_SELECTOR_CERT_FOUND
```

- Mathematical claim supported:
  - Local/non-terminal single-cell certificate for the selected contribution
    of algebraic mixed-collar cell `N13` under the accepted overlap
    convention.
  - On the full displayed closed box, all earlier selected-leaf priority
    tests are strictly positive, the selected contribution is nonempty by an
    exact raw-owned `S_24<0` witness, the four accepted Kharitonov vertices
    are Hurwitz, and the fixed exact-order-five numerator `(s+1)^5` gives
    strict all-frequency `SPR5` positivity on all four vertices.
  - The fixed-`b` Kharitonov bridge packet supports the local interval-family
    step for this supplied numerator on this cell.
- Remaining proof obligations:
  - This packet does not close the algebraic mixed collar
    `(4817457/102400000,alpha)`. Other sidecar cells remain separate
    obligations.
  - Alpha-exterior bookkeeping, off-chart `BND_(2,4)` regions, full
    top-level `BND_(2,4)` coverage, full 46-leaf atlas coverage, final
    assembly, and the original fifth-order target proof remain open.
  - No counterexample, obstruction, global cover, or branch exhaustion is
    claimed here.

## Recommendation
PASS_AUDIT for this local/non-terminal algebraic single-cell certificate only.

Local/non-terminal status: this artifact certifies only the selected
contribution of `N13` in the algebraic mixed collar
`(4817457/102400000,alpha)` at `r=1/4`. It is not a full shell cover, not a
top-level `BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof,
not a counterexample, not an obstruction, and not branch exhaustion.

PASS_AUDIT
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_4817457_102400000_alpha_N13_certificate_1.md
