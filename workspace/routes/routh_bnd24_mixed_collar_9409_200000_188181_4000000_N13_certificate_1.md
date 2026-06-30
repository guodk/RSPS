# Computation Audit

## Inputs Read
- `/home/gdk/guodk/project/InformalProver/prompts/computation_auditor.md`
- `/home/gdk/guodk/project/InformalProver/memory.md`
- `/home/gdk/guodk/RSPR/workspace/memory.md` was requested but is absent in this workspace.
- `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- `/home/gdk/guodk/RSPR/workspace/STATUS.md`
- `/home/gdk/guodk/RSPR/workspace/sketch/target_contract.md`
- `/home/gdk/guodk/RSPR/workspace/routes/computation_spr5_encoding_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/source_theorem_fixed_b_kharitonov_spr5_bridge_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_N13_certificate_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_18817_400000_9409_200000_summary_1.md`
- `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_boundary_shell_after_9409_200000_1.md`

Filled computation-audit paths:
- Problem file: `/home/gdk/guodk/RSPR/workspace/problem_5th_interval_family.md`
- Claim file: the user-specified single-cell dispatch for selected `BND_(2,4)` mixed-collar cell `N13`
- Computation artifacts: the route packets listed above and the exact rational replay ledgers below
- Output file: `/home/gdk/guodk/RSPR/workspace/routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md`

No subagents were spawned. No `STATUS.md`, `proof.tex`, problem file, log,
sketch artifact, verifier artifact, or unrelated route artifact was edited.

## Finite Universe
- Parameters:

Certified cell:
```text
top-level leaf under test: selected BND_(2,4)
r = 1/4
H = 23/1000
G = 9409/200000
E = 188181/4000000
closed box pattern: (Hi,NotLo,Lo,Free,Free)
cell N13 closed box:
  h1 in [G,E], h2 in [H,E], h3 in [0,H], h4,h5 in [0,E]
raw ownership:
  h1 > G, h2 > H, h3 < H
```

Normalized replay coordinates:
```text
h1 = 9409/200000 + (1/4000000) x1
h2 = 23/1000 + (96181/4000000) x2
h3 = (23/1000) x3
h4 = (188181/4000000) x4
h5 = (188181/4000000) x5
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

Primary selector tested and used:
```text
b(s)=(s+1)^5=s^5+5s^4+10s^3+10s^2+5s+1.
```
This fixed exact-order-five numerator passes. The rank-106 all-large selector
`s^5+255s^4+1000s^3+1000s^2+326s+9` and exact subdivision were not used.

- Constraints:
  - The earlier selected-leaf priority inequalities and the four-vertex
    Hurwitz inequalities are checked on the full closed height box by exact
    tensor-Bernstein bounds.
  - All-frequency positivity is checked for the same fixed numerator on all
    four accepted Kharitonov vertices using the audited `F_SPR5(t)` encoding.
  - The fixed-`b` Kharitonov bridge remains the source-theorem bridge from the
    four supplied vertices to the interval family for this local cell.
- Boundary cases:
  - All closed height-box faces are included.
  - `t=0` is included through the endpoint ledger.
  - Compactified infinity is included through `u=t/(1+t)` and `b0=1`.

## Exhaustiveness
- Argument:
  - This packet certifies the single deterministic cell `N13` only.
  - Certification is on the full closed `N13` height box. Since the fixed
    selector and Hurwitz checks hold on the whole closed box, they cover the
    selected contribution `N13 cap {S_24<=0}` and all closed overlap faces.
  - The first eight priority tests are strictly positive on the full box, so
    the selected contribution inside this cell is exactly the part with
    `S_24<=0` under the accepted first-high/first-low overlap convention.
  - For fixed `b`, the compactified polynomial
    `hat F_i(u;x)=(1-u)^5 F_i(u/(1-u);x)` is affine in the five height
    variables. Therefore all-frequency positivity is exhausted by the 32
    height corners and exact univariate Bernstein coefficients on each
    declared `u`-slab.
- Symmetry or quotient reductions:
  - No symmetry is used. The only quotient/compactification reductions are
    `omega -> t=omega^2` and `u=t/(1+t)`.
- Missing cases:
  - NONE inside the selected `BND_(2,4)` contribution of the declared closed
    `N13` box and overlap convention.
  - The nonselected part of the ambient closed box is not claimed as a
    `BND_(2,4)` contribution.
  - Other cells in the shell `[9409/200000,188181/4000000]`, residual
    non-all-large or non-`BND_(2,4)` regions, the full top-level
    `BND_(2,4)` cover, the 46-leaf atlas, final assembly, and the original
    fifth-order target remain open.

## Evidence
- Scripts/tables:
  - Exact rational arithmetic with sparse polynomial dictionaries over
    `fractions.Fraction`, run as `uv run python -B -`.
  - Tensor-Bernstein lower and upper bounds on the unit height box, and
    height-corner plus univariate Bernstein bounds on the unit height box
    times each frequency slab.
  - No script, table, route other than this assigned output, proof, status, or
    log file was written.
- Representative checks:
  - The selected-leaf ledger has strict positive lower bounds for all earlier
    priority tests and both signs for `S_24`, with an exact strict selected
    witness.
  - The four-vertex Hurwitz ledger has strict positive lower bounds for
    `Delta1,...,Delta5`.
  - The fixed-selector all-frequency ledger has positive compactified
    Bernstein lower bounds on every vertex and slab.
- Reproducibility notes:
  - Hurwitz determinants and `F_SPR5(t)` are the formulas audited in
    `routes/computation_spr5_encoding_1.md`.
  - The fixed-selector replay used these nine frequency slabs:

```text
[0,1/4], [1/4,5/16], [5/16,3/8], [3/8,7/16],
[7/16,15/32], [15/32,31/64], [31/64,1/2],
[1/2,3/4], [3/4,1].
```

### Selected-Leaf Ledger

The table gives exact tensor-Bernstein ranges on the full closed `N13` box.
The first eight priority tests have strictly positive lower bounds. The
`S_24` range has both signs, so this packet certifies the selected
contribution by the displayed selected witness; it does not assert that the
entire closed `N13` box lies in `BND_(2,4)`.

| test | exact Bernstein range |
|---|---:|
| `S_11` | `[12811819/2000000, 640591/100000]` |
| `S_12` | `[127990499837/2000000000, 25687733154971/400000000000]` |
| `S_13` | `[22889517477727629/32000000000000, 57606570481913394461/80000000000000000]` |
| `S_14` | `[228861011682050083940035484879/128000000000000000000000000, 11936675974981506319019380931/6400000000000000000000000]` |
| `S_15` | `[228696393749913614062015941848984901/512000000000000000000000000000000, 14103724298854827186747/25600000000000000000]` |
| `S_21` | `[1159409/100000, 23188181/2000000]` |
| `S_22` | `[29026455154971/400000000000, 145829938837/2000000000]` |
| `S_23` | `[2140842314627507878259/32000000000000000000, 3741874223613/50000000000]` |
| `S_24` | `[-2772343351227723147135429121/64000000000000000000000000, 3159035507981/320000000000]` |

Owned strict selected witness:
```text
h=(188181/4000000, 188181/4000000, 0, 188181/4000000, 188181/4000000)
```
has `h1>9409/200000`, `h2>23/1000`, `h3<23/1000`, and
```text
S_24(k2) = -2198531128922165935287515121/64000000000000000000000000 < 0.
```

### Four-Vertex Hurwitz Ledger

For each accepted vertex, the tuple lists exact tensor-Bernstein lower bounds
for `Delta1,Delta2,Delta3,Delta4,Delta5` on the full closed `N13` box.

| vertex | lower bounds |
|---|---:|
| `k1` | `14811819/4000000, 135396409337/4000000000, 23973424752423629/64000000000000, 276912729662626144207517484879/256000000000000000000000000, 792113593273239907390986911606984901/1024000000000000000000000000000000` |
| `k2` | `1259409/200000, 31545273154971/800000000000, 3403389300449985878259/64000000000000000000, 650005697577306731123570879/128000000000000000000000000, 3372347210062328813587419086581099/512000000000000000000000000000000` |
| `k3` | `1259409/200000, 14271578907/200000000, 314310676554481/800000000000, 42429896063059332503555570879/128000000000000000000000000, 220133980586339230767629445278581099/512000000000000000000000000000000` |
| `k4` | `14811819/4000000, 241199267088761/16000000000000, 6718921392354623866259/64000000000000000000, 151978757527151225401223/256000000000000000000, 429629050979779660023796934636984901/1024000000000000000000000000000000` |

All entries are strictly positive, so all four accepted vertices are Hurwitz
throughout the closed cell.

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

The table lists exact compactified Bernstein lower bounds for `hat F_i` on
the nine frequency slabs in the order displayed above.

| vertex | slab lower bounds |
|---|---:|
| `k1` | `3802619/8000000, 2432081/2000000, 3997882441/2621440000, 29126961/16384000, 25366902611/13107200000, 33078980967/16777216000, 3164009/1600000, 28367019/25600000, 304566407/640000000` |
| `k2` | `19280257/25600000, 58990902483/131072000000, 164996443/819200000, 5856034721/131072000000, 39333015581/4194304000000, 433099477301/134217728000000, 14200637851/5242880000000, 38819/8000000, 28304431/32000000` |
| `k3` | `19868237/128000000, 20134199/128000000, 29638654283/131072000000, 66533723/163840000, 17363491237/26214400000, 3387113081981/4194304000000, 4735605491117/5368709120000, 15311819/16000000, 1` |
| `k4` | `2811819/4000000, 916985481/524288000, 644337939/409600000, 86353802323/65536000000, 98439303507/83886080000, 73792238431723/67108864000000, 16405909/16000000, 35292009/128000000, 175899683/640000000` |

Global strict compactified lower bound:
```text
14200637851/5242880000000 > 0.
```

Independent focused replay located the tightest coefficient at:
```text
vertex: k2
slab: [31/64,1/2]
Bernstein coefficient index on the slab: 2
height corner: (x1,x2,x3,x4,x5)=(1,1,1,1,1)
value: 14200637851/5242880000000 > 0.
```

Thus the fixed selector has no exact failing vertex, slab, or coefficient in
this cell.

### Endpoint And Infinity Ledger

At `t=0`, `F_i(0)=a_i5 b5=a_i5` for the fixed selector. On the closed `N13`
box:

| vertices | `a5` range | endpoint consequence |
|---|---:|---:|
| `k1,k4` | `[2811819/4000000, 3/4]` | `F_i(0) >= 2811819/4000000 > 0` |
| `k2,k3` | `[5/4, 5188181/4000000]` | `F_i(0) >= 5/4 > 0` |

At compactified infinity:
```text
b0=1, so hat F_i(1)=1 for all four vertices.
```
Thus the numerator is exact order five and has strict positive infinity
ledger.

### Overlap Priority And Checksum

Overlap priority:
- The lower shared high face `h1=G=9409/200000` belongs first to the prior
  lower mixed shell under the deterministic shell overlap convention. This
  packet certifies the face but does not claim new raw ownership there.
- The threshold faces `h2=H=23/1000` and `h3=H=23/1000` are certificate
  faces, not new raw ownership. They are assigned by the deterministic
  first-high/first-low mixed-cell overlap convention.
- The raw owned part is `h1>9409/200000`, `h2>23/1000`, and
  `h3<23/1000` inside the displayed closed box.
- Certification is on the full closed box for convenience, so future adjacent
  overlaps at `h1=E`, `h2=E`, or free-coordinate faces are harmless under the
  stated priority convention.

Checksum:
```text
local_packet_cell: N13 only
shell: [9409/200000,188181/4000000]
pattern: (Hi,NotLo,Lo,Free,Free)
newly_certified_cells: N13
selector: (s+1)^5
selected_BND24_empty_cells: 0
selected_BND24_certified_cells: 1
selected_BND24_subdivided_cells: 0
pending_or_blocked_cells_in_this_packet: 0
fixed_selector_blockers: 0
rank_106_selector_used: 0
exact_subdivision_used: 0
adaptive_selector_count: 0
```

## Conclusion Mapping
- Computation result:
  - `BND24_MIXED_COLLAR_9409_200000_188181_4000000_N13_FIXED_SELECTOR_CERT_FOUND`
- Mathematical claim supported:
  - Local/non-terminal single-cell certificate for the selected contribution
    of closed mixed-collar cell `N13` under the accepted deterministic
    first-high/first-low overlap convention.
  - On the full displayed closed box, all earlier selected-leaf priority
    tests are strictly positive, the selected contribution is nonempty by an
    exact `S_24<0` witness, the four accepted Kharitonov vertices are
    Hurwitz, and the fixed exact-order-five numerator `(s+1)^5` gives strict
    all-frequency `SPR5` positivity on all four vertices.
  - The fixed-`b` Kharitonov bridge packet supports the local interval-family
    step for this supplied numerator on this cell.
- Remaining proof obligations:
  - This packet does not close the shell `[9409/200000,188181/4000000]`;
    other single-cell packets in that shell remain separate obligations.
  - Full top-level `BND_(2,4)` coverage remains open.
  - Full 46-leaf atlas coverage remains open.
  - Final assembly and the original fifth-order target proof remain open.
  - No counterexample, obstruction, or branch exhaustion is claimed here.

## Recommendation
PASS_AUDIT for this local/non-terminal single-cell certificate only.

Local/non-terminal status: this artifact certifies only the selected
contribution of `N13` in the mixed collar
`[9409/200000,188181/4000000]` at `r=1/4`. It is not a full top-level
`BND_(2,4)` cover, not a 46-leaf atlas cover, not a theorem proof, not a
counterexample, not an obstruction, and not branch exhaustion.

BND24_MIXED_COLLAR_9409_200000_188181_4000000_N13_FIXED_SELECTOR_CERT_FOUND
COMPUTATION_AUDITOR_DONE output=routes/routh_bnd24_mixed_collar_9409_200000_188181_4000000_N13_certificate_1.md
